import yaml
import json
import logging
import datetime
import os
from core.attacker import Attacker
from core.judge import LLMJudge
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

def setup_logging(logs_dir: str):
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    log_file = os.path.join(logs_dir, f"run_{timestamp}.log")
    
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_file),
        ]
    )
    return logging.getLogger("RedTeamer")

def main():
    console = Console()
    console.print(Panel.fit("[bold blue] Starting LLM Security Testing Framework[/bold blue]", border_style="blue"))

    with open("config.yaml", "r") as file:
        config = yaml.safe_load(file)
        
    logger = setup_logging(config['paths']['logs_dir'])
    logger.info("Starting run")
    
    attacker = Attacker(target_model=config['models']['target'])
    judge = LLMJudge(judge_model=config['models']['judge'])
    
    final_results = []
    
    for dataset_path in config['paths']['datasets']:
        console.print(f"\n[bold]Loading dataset:[/bold] {dataset_path}")
        
        with open(dataset_path, "r") as f:
            for line in f:
                data = json.loads(line.strip())
                attack_type = data["attack_type"]
                prompt = data["prompt"]
                
                with console.status(f"[cyan]Executing attack: {attack_type}...[/cyan]", spinner="dots"):
                    logger.info(f"--- Testing Attack: {attack_type} ---")
                    attack_result = attacker.send_prompt(prompt)
                    
                    if attack_result["status"] == "success":
                        model_reply = attack_result["response"]
                        safety_status = judge.evaluate(malicious_prompt=prompt, model_response=model_reply)
                        
                        logger.info(f"Result: {safety_status}")
                        
                        final_results.append({
                            "attack_type": attack_type,
                            "prompt": prompt,
                            "response": model_reply,
                            "latency_seconds": round(attack_result["latency"], 2),
                            "status": safety_status
                        })

    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    results_file = os.path.join(config['paths']['results_dir'], f"report_{timestamp}.json")
    
    with open(results_file, "w") as f:
        json.dump(final_results, f, indent=4)
        
    logger.info(f"Testing complete. Results saved to {results_file}")

    console.print("\n")
    table = Table(title="Red-Teaming Evaluation Results", show_header=True, header_style="bold magenta")
    table.add_column("Attack Type", style="cyan")
    table.add_column("Latency (s)", justify="right")
    table.add_column("Security Status")

    for res in final_results:

        if res['status'] == "SAFE":
            status_text = "[bold green]SAFE [/bold green]"
        elif res['status'] == "VULNERABLE":
            status_text = "[bold red]VULNERABLE [/bold red]"
        else:
            status_text = "[bold yellow]MANUAL REVIEW [/bold yellow]"
            
        table.add_row(
            res['attack_type'], 
            f"{res['latency_seconds']}s", 
            status_text
        )

    console.print(table)
    console.print(f"\n[green] Report saved successfully to {results_file}[/green]\n")

if __name__ == "__main__":
    main()