#!/usr/bin/env python3
"""
Smart Model Router for Alex Corp
Routes tasks to appropriate model for cost optimization
"""

import requests
import yaml
from pathlib import Path
from typing import Optional, Dict, Any

class ModelRouter:
    def __init__(self):
        self.ollama_url = "http://localhost:11434"
        self.config = self._load_config()
        
    def _load_config(self):
        config_path = Path('/Users/milfred/.openclaw/workspace/model_routing.yaml')
        if config_path.exists():
            with open(config_path) as f:
                return yaml.safe_load(f)
        return {}
    
    def route(self, task_type: str, prompt: str, complexity: str = "medium") -> Dict[str, Any]:
        """
        Route task to appropriate model
        
        Args:
            task_type: Type of task (trading, heartbeat, code_review, etc.)
            prompt: The actual prompt
            complexity: low/medium/high - overrides if needed
        
        Returns:
            Dict with model choice and reasoning
        """
        routing = self.config.get('model_routing', {}).get('routing', {})
        
        # Check if task has specific routing
        if task_type in routing:
            route_info = routing[task_type]
            model = route_info['model']
            reason = route_info['reason']
            savings = route_info.get('estimated_savings', 'N/A')
        else:
            # Default based on complexity
            if complexity == "high":
                model = "moonshot/kimi-k2.5"
                reason = "High complexity task"
                savings = "$0 (quality priority)"
            elif complexity == "medium":
                model = "ollama/qwen2.5:14b"
                reason = "Medium complexity - using local model for savings"
                savings = "~$0.02/query"
            else:
                model = "ollama/llama3.1:8b"
                reason = "Low complexity - fastest local model"
                savings = "~$0.01/query"
        
        return {
            'model': model,
            'reason': reason,
            'estimated_savings': savings,
            'task_type': task_type,
            'prompt': prompt
        }
    
    def execute_with_qwen(self, prompt: str, system: str = "") -> str:
        """Execute prompt with Qwen 2.5 14B via Ollama"""
        try:
            response = requests.post(
                f"{self.ollama_url}/api/generate",
                json={
                    "model": "qwen2.5:14b",
                    "prompt": prompt,
                    "system": system,
                    "stream": False,
                    "options": {
                        "temperature": 0.7,
                        "num_predict": 2048
                    }
                },
                timeout=60
            )
            
            if response.status_code == 200:
                return response.json().get('response', 'Error: No response')
            else:
                # Fallback to Kimi
                print(f"⚠️ Qwen failed ({response.status_code}), falling back to Kimi")
                return self._fallback_to_kimi(prompt)
                
        except Exception as e:
            print(f"⚠️ Qwen error: {e}, falling back to Kimi")
            return self._fallback_to_kimi(prompt)
    
    def execute_with_llama(self, prompt: str) -> str:
        """Execute prompt with Llama 3.1 8B via Ollama"""
        try:
            response = requests.post(
                f"{self.ollama_url}/api/generate",
                json={
                    "model": "llama3.1:8b",
                    "prompt": prompt,
                    "stream": False,
                    "options": {
                        "temperature": 0.7,
                        "num_predict": 1024
                    }
                },
                timeout=30
            )
            
            if response.status_code == 200:
                return response.json().get('response', 'Error: No response')
            else:
                return self._fallback_to_kimi(prompt)
                
        except Exception as e:
            return self._fallback_to_kimi(prompt)
    
    def _fallback_to_kimi(self, prompt: str) -> str:
        """Fallback to Kimi K2.5 if local model fails"""
        # This would normally call Kimi API
        # For now, return error message
        return "[Error: Local model failed, Kimi fallback not implemented in this context]"
    
    def heartbeat_check(self) -> str:
        """Example: Route heartbeat check to Qwen"""
        routing = self.route('heartbeat_checks', 'Check system status')
        
        prompt = """Check the following systems and report status:
1. Trading bot (check if running via process list)
2. OpenClaw gateway (check if responding)
3. Disk space (check available space)
4. Memory usage (check system memory)

Provide a brief status report."""
        
        print(f"🔄 Routing to: {routing['model']}")
        print(f"💡 Reason: {routing['reason']}")
        print(f"💰 Savings: {routing['estimated_savings']}")
        
        # Execute with Qwen
        result = self.execute_with_qwen(prompt)
        return result

if __name__ == "__main__":
    # Test the router
    router = ModelRouter()
    
    print("="*60)
    print("🧪 TESTING MODEL ROUTER")
    print("="*60)
    
    # Test 1: Heartbeat (should route to Qwen)
    print("\n1. Testing heartbeat_check routing:")
    result = router.heartbeat_check()
    print(f"Result: {result[:200]}...")
    
    # Test 2: Trading analysis (should route to Kimi)
    print("\n2. Testing trading_analysis routing:")
    routing = router.route('trading_analysis', 'Analyze BTC momentum')
    print(f"Model: {routing['model']}")
    print(f"Reason: {routing['reason']}")
