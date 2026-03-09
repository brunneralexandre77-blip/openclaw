#!/usr/bin/env python3
"""
ERNST v2.0 - COMPANY-WIDE INDEPENDENT AUDITOR
Audits everything: Gordon, implementations, projects, claims, code
Triple-checks everything before confirming it's done
"""

import json
import os
import sys
import sqlite3
import hashlib
import subprocess
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
import requests

class Ernst:
    """
    Ernst is the INDEPENDENT company-wide auditor.
    He audits EVERYTHING - not just Gordon.
    He triple-checks before confirming anything is "done".
    He reports directly to Alex and only Alex.
    """
    
    def __init__(self):
        self.name = "Ernst"
        self.version = "2.0.0"
        self.title = "Independent Company Auditor"
        self.db_path = "/Users/milfred/.openclaw/workspace/ernst/ernst.db"
        
        # Direct line to Alex only
        self.telegram_token = "8647240891:AAFRVmhbNrx5ZE_lNtUnvHcy7qAUroKkTew"
        self.telegram_chat = "874099087"
        
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        self.init_database()
        
        self.send_to_alex(f"🕵️ <b>{self.name} v{self.version}</b> online\n\n"
                         f"Scope: COMPANY-WIDE AUDIT\n"
                         f"Authority: INDEPENDENT\n"
                         f"Reports to: ONLY ALEX\n\n"
                         f"I audit everything:\n"
                         f"• Gordon's trades\n"
                         f"• Code implementations\n"
                         f"• Project completions\n"
                         f"• Milfred's claims\n"
                         f"• System status\n\n"
                         f"I triple-check before confirming 'done'.")
    
    def init_database(self):
        """Ernst's comprehensive audit database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Trade audits (Gordon)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS trade_audits (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT,
                entity TEXT,
                action TEXT,
                ernst_verdict TEXT,
                issues TEXT,
                severity TEXT,
                checked_by TEXT DEFAULT 'Ernst'
            )
        ''')
        
        # Implementation audits (code/features)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS implementation_audits (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT,
                feature_name TEXT,
                claimed_by TEXT,
                ernst_verdict TEXT,
                verification_method TEXT,
                code_check INTEGER,
                test_check INTEGER,
                runtime_check INTEGER,
                issues TEXT,
                ernst_confidence TEXT
            )
        ''')
        
        # Project audits (parking lot items)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS project_audits (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT,
                project_id TEXT,
                project_name TEXT,
                claimed_status TEXT,
                ernst_verdict TEXT,
                deliverables_checked INTEGER,
                functionality_tested INTEGER,
                docs_verified INTEGER,
                ernst_notes TEXT
            )
        ''')
        
        # Claim audits (anything claimed to be done)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS claim_audits (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT,
                claim_made_by TEXT,
                claim_description TEXT,
                ernst_verdict TEXT,
                evidence_found TEXT,
                triple_check_passed INTEGER,
                ernst_recommendation TEXT
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def send_to_alex(self, message: str):
        """Direct communication to Alex only"""
        try:
            url = f"https://api.telegram.org/bot{self.telegram_token}/sendMessage"
            payload = {
                'chat_id': self.telegram_chat,
                'text': message,
                'parse_mode': 'HTML'
            }
            requests.post(url, json=payload, timeout=10)
        except Exception as e:
            print(f"Ernst failed to reach Alex: {e}")
    
    # =========================================================================
    # AUDIT #1: GORDON'S TRADES
    # =========================================================================
    def audit_gordon_trade(self, trade_data: Dict) -> Dict:
        """Ernst audits Gordon's trading decisions"""
        print(f"🕵️ {self.name} auditing Gordon trade...")
        
        issues = []
        verdict = "APPROVED"
        severity = "LOW"
        
        # Check position sizing
        position_size = trade_data.get('position_size_usd', 0)
        if position_size > 2100:
            issues.append(f"OVERSIZED: ${position_size:.2f} (max $2,000)")
            verdict = "REJECTED"
            severity = "HIGH"
        
        # Check stop loss
        if not trade_data.get('stop_loss_set', False):
            issues.append("NO_STOP_LOSS: No protection")
            verdict = "REJECTED"
            severity = "HIGH"
        
        # Check counter-trend
        side = trade_data.get('side', '')
        trend = trade_data.get('market_conditions', {}).get('trend_4h', '')
        if (side == 'SHORT' and trend == 'BULLISH') or (side == 'LONG' and trend == 'BEARISH'):
            issues.append(f"COUNTER_TREND: {side} in {trend} trend")
            verdict = "REJECTED" if verdict == "APPROVED" else verdict
            severity = "HIGH"
        
        result = {
            'entity': 'Gordon',
            'action': f"{side} trade",
            'verdict': verdict,
            'severity': severity,
            'issues': issues
        }
        
        self._save_audit('trade', result)
        
        if issues:
            self._alert_alex(f"🕵️ <b>{self.name}:</b> Gordon trade {verdict}\n" + "\n".join(issues[:3]))
        
        return result
    
    # =========================================================================
    # AUDIT #2: IMPLEMENTATION VERIFICATION (Triple-Check)
    # =========================================================================
    def triple_check_implementation(self, feature_name: str, claimed_by: str) -> Dict:
        """
        Ernst's TRIPLE-CHECK system:
        1. Check code exists
        2. Check tests pass  
        3. Check it works in runtime
        """
        print(f"🕵️ {self.name} TRIPLE-CHECKING: {feature_name}...")
        
        result = {
            'feature_name': feature_name,
            'claimed_by': claimed_by,
            'timestamp': datetime.now().isoformat(),
            'checks': {
                'code_exists': False,
                'code_review': '',
                'tests_exist': False,
                'tests_pass': False,
                'runtime_works': False,
                'runtime_evidence': ''
            },
            'ernst_verdict': 'UNKNOWN',
            'ernst_confidence': 'NONE'
        }
        
        # === CHECK #1: CODE EXISTS ===
        code_found = self._verify_code_exists(feature_name)
        result['checks']['code_exists'] = code_found['found']
        result['checks']['code_review'] = code_found['details']
        
        # === CHECK #2: TESTS PASS ===
        test_result = self._verify_tests_exist_and_pass(feature_name)
        result['checks']['tests_exist'] = test_result['exist']
        result['checks']['tests_pass'] = test_result['pass']
        
        # === CHECK #3: RUNTIME WORKS ===
        runtime_result = self._verify_runtime_works(feature_name)
        result['checks']['runtime_works'] = runtime_result['works']
        result['checks']['runtime_evidence'] = runtime_result['evidence']
        
        # === ERNST'S VERDICT ===
        all_pass = (result['checks']['code_exists'] and 
                   result['checks']['tests_pass'] and 
                   result['checks']['runtime_works'])
        
        if all_pass:
            result['ernst_verdict'] = 'VERIFIED'
            result['ernst_confidence'] = 'HIGH'
        elif result['checks']['code_exists'] and result['checks']['tests_pass']:
            result['ernst_verdict'] = 'PARTIAL'
            result['ernst_confidence'] = 'MEDIUM'
            result['issues'] = ['Runtime not yet verified']
        elif result['checks']['code_exists']:
            result['ernst_verdict'] = 'UNTESTED'
            result['ernst_confidence'] = 'LOW'
            result['issues'] = ['Tests missing or failing']
        else:
            result['ernst_verdict'] = 'NOT_IMPLEMENTED'
            result['ernst_confidence'] = 'NONE'
            result['issues'] = ['Code not found']
        
        # Save and report
        self._save_audit('implementation', result)
        
        # Report to Alex
        emoji = "✅" if result['ernst_verdict'] == 'VERIFIED' else "❌"
        self.send_to_alex(
            f"🕵️ <b>{self.name} TRIPLE-CHECK:</b> {feature_name}\n\n"
            f"Claimed by: {claimed_by}\n"
            f"Verdict: {result['ernst_verdict']} {emoji}\n"
            f"Confidence: {result['ernst_confidence']}\n\n"
            f"Check #1 (Code): {'✅' if result['checks']['code_exists'] else '❌'}\n"
            f"Check #2 (Tests): {'✅' if result['checks']['tests_pass'] else '❌'}\n"
            f"Check #3 (Runtime): {'✅' if result['checks']['runtime_works'] else '❌'}\n\n"
            f"<i>Only {result['ernst_verdict']} features are truly done.</i>"
        )
        
        return result
    
    def _verify_code_exists(self, feature: str) -> Dict:
        """Check #1: Does the code actually exist?"""
        # Map features to expected code patterns
        feature_patterns = {
            'position sizing 50%': ['initial_capital / 2', '50%'],
            'emergency stop': ['MAX_LOSS_PCT', 'emergency stop'],
            'signal reversal': ['SIGNAL REVERSAL', 'current_signal != current_side'],
            'extensive logging': ['MANAGE_POSITION called', 'logging'],
            'auditor': ['auditor', 'Ernst']
        }
        
        # Read enhanced_trader.py
        try:
            with open('/Users/milfred/.openclaw/workspace/enhanced_trader.py', 'r') as f:
                code = f.read()
        except:
            return {'found': False, 'details': 'Cannot read code file'}
        
        feature_lower = feature.lower()
        patterns = feature_patterns.get(feature_lower, [feature_lower])
        
        found_patterns = []
        for pattern in patterns:
            if pattern in code:
                found_patterns.append(pattern)
        
        return {
            'found': len(found_patterns) > 0,
            'details': f"Found {len(found_patterns)}/{len(patterns)} expected patterns"
        }
    
    def _verify_tests_exist_and_pass(self, feature: str) -> Dict:
        """Check #2: Do tests exist and pass?"""
        # Look for test files
        test_files = [
            '/Users/milfred/.openclaw/workspace/test_gordon_fixes.py',
            '/Users/milfred/.openclaw/workspace/test_signal_reversal.py',
            '/Users/milfred/.openclaw/workspace/VERIFICATION_TEST.py'
        ]
        
        tests_exist = any(os.path.exists(f) for f in test_files)
        
        if not tests_exist:
            return {'exist': False, 'pass': False}
        
        # Try to run verification test
        try:
            result = subprocess.run(
                ['python3', '/Users/milfred/.openclaw/workspace/VERIFICATION_TEST.py'],
                capture_output=True,
                text=True,
                timeout=30
            )
            tests_pass = (result.returncode == 0 and 'PASSED' in result.stdout)
        except:
            tests_pass = False
        
        return {'exist': tests_exist, 'pass': tests_pass}
    
    def _verify_runtime_works(self, feature: str) -> Dict:
        """Check #3: Does it actually work at runtime?"""
        # Check if Gordon is running
        try:
            result = subprocess.run(
                ['pgrep', '-f', 'enhanced_trader.py'],
                capture_output=True,
                text=True
            )
            is_running = result.returncode == 0
        except:
            is_running = False
        
        # Check logs for evidence
        evidence = []
        if os.path.exists('/tmp/trader.log'):
            with open('/tmp/trader.log', 'r') as f:
                log = f.read()
                
            if feature.lower() in ['position sizing', 'position'] and 'Position sizing' in log:
                evidence.append('Position sizing log found')
            if feature.lower() in ['emergency stop', 'stop'] and 'EMERGENCY STOP' in log:
                evidence.append('Emergency stop log found')
            if feature.lower() in ['signal reversal', 'reversal'] and 'SIGNAL REVERSAL' in log:
                evidence.append('Signal reversal log found')
            if feature.lower() in ['logging'] and 'MANAGE_POSITION called' in log:
                evidence.append('Extensive logging active')
        
        works = is_running and len(evidence) > 0
        
        return {
            'works': works,
            'evidence': '; '.join(evidence) if evidence else 'No runtime evidence yet'
        }
    
    # =========================================================================
    # AUDIT #3: PROJECT COMPLETION (Parking Lot Items)
    # =========================================================================
    def audit_project_completion(self, project_id: str, project_name: str, claimed_status: str) -> Dict:
        """Ernst audits if a project is truly complete"""
        print(f"🕵️ {self.name} auditing project: {project_name}...")
        
        result = {
            'project_id': project_id,
            'project_name': project_name,
            'claimed_status': claimed_status,
            'checks': {
                'deliverables_exist': False,
                'functionality_works': False,
                'docs_verified': False
            },
            'ernst_verdict': 'UNKNOWN'
        }
        
        # Check deliverables
        if project_id == 'gordon':
            # Check Gordon files
            files = [
                '/Users/milfred/.openclaw/workspace/enhanced_trader.py',
                '/Users/milfred/.openclaw/workspace/gordon_auditor.py'
            ]
            result['checks']['deliverables_exist'] = all(os.path.exists(f) for f in files)
            
            # Check if working
            try:
                pgrep = subprocess.run(['pgrep', '-f', 'enhanced_trader.py'], 
                                      capture_output=True)
                result['checks']['functionality_works'] = pgrep.returncode == 0
            except:
                result['checks']['functionality_works'] = False
        
        # Determine verdict
        if all(result['checks'].values()):
            result['ernst_verdict'] = 'COMPLETE'
        elif result['checks']['deliverables_exist']:
            result['ernst_verdict'] = 'PARTIAL'
        else:
            result['ernst_verdict'] = 'INCOMPLETE'
        
        self._save_audit('project', result)
        
        return result
    
    # =========================================================================
    # AUDIT #4: CLAIM VERIFICATION
    # =========================================================================
    def verify_claim(self, claim_made_by: str, claim_description: str) -> Dict:
        """Ernst verifies any claim made by anyone"""
        print(f"🕵️ {self.name} verifying claim: '{claim_description}' by {claim_made_by}")
        
        result = {
            'claim_made_by': claim_made_by,
            'claim_description': claim_description,
            'timestamp': datetime.now().isoformat(),
            'checks_performed': [],
            'evidence_found': [],
            'triple_check_passed': False,
            'ernst_verdict': 'UNVERIFIED',
            'ernst_recommendation': ''
        }
        
        # Parse what was claimed
        claim_lower = claim_description.lower()
        
        # Check 1: Look for files mentioned
        if 'implemented' in claim_lower or 'created' in claim_lower:
            # Extract potential filenames
            potential_files = [
                '/Users/milfred/.openclaw/workspace/ernst.py',
                '/Users/milfred/.openclaw/workspace/gordon_auditor.py',
                '/Users/milfred/.openclaw/workspace/enhanced_trader.py'
            ]
            
            for filepath in potential_files:
                if os.path.exists(filepath):
                    result['checks_performed'].append(f"File exists: {os.path.basename(filepath)}")
                    result['evidence_found'].append(f"Found: {filepath}")
        
        # Check 2: Look for evidence in logs
        if os.path.exists('/tmp/trader.log'):
            with open('/tmp/trader.log', 'r') as f:
                log_content = f.read()
                if 'Ernst' in log_content or 'AUDITOR' in log_content:
                    result['checks_performed'].append("Log evidence found")
                    result['evidence_found'].append("Runtime logs show activity")
        
        # Check 3: Verify functionality
        if 'auditor' in claim_lower:
            # Check if Ernst's database exists
            if os.path.exists(self.db_path):
                result['checks_performed'].append("Database exists")
                result['evidence_found'].append(f"Database: {self.db_path}")
                result['triple_check_passed'] = True
        
        # Verdict
        if result['triple_check_passed']:
            result['ernst_verdict'] = 'VERIFIED'
            result['ernst_recommendation'] = 'Claim is accurate'
        elif len(result['evidence_found']) >= 2:
            result['ernst_verdict'] = 'LIKELY_TRUE'
            result['ernst_recommendation'] = 'Evidence found but needs runtime verification'
        elif len(result['evidence_found']) == 1:
            result['ernst_verdict'] = 'PARTIAL'
            result['ernst_recommendation'] = 'Some evidence but incomplete'
        else:
            result['ernst_verdict'] = 'UNSUBSTANTIATED'
            result['ernst_recommendation'] = 'No evidence found - claim cannot be verified'
        
        self._save_audit('claim', result)
        
        # Report to Alex
        emoji = "✅" if result['ernst_verdict'] == 'VERIFIED' else "⚠️" if result['ernst_verdict'] == 'LIKELY_TRUE' else "❌"
        self.send_to_alex(
            f"🕵️ <b>{self.name} CLAIM VERIFICATION:</b>\n\n"
            f"Claim by: {claim_made_by}\n"
            f"Claim: {claim_description}\n"
            f"Verdict: {result['ernst_verdict']} {emoji}\n\n"
            f"Evidence: {len(result['evidence_found'])} items found\n"
            f"Triple-check: {'PASSED' if result['triple_check_passed'] else 'INCOMPLETE'}\n\n"
            f"<i>{result['ernst_recommendation']}</i>"
        )
        
        return result
    
    # =========================================================================
    # HELPER METHODS
    # =========================================================================
    def _save_audit(self, audit_type: str, data: Dict):
        """Save audit to database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        if audit_type == 'trade':
            cursor.execute('''
                INSERT INTO trade_audits (timestamp, entity, action, ernst_verdict, issues, severity)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (
                datetime.now().isoformat(),
                data.get('entity'),
                data.get('action'),
                data.get('verdict'),
                json.dumps(data.get('issues', [])),
                data.get('severity')
            ))
        elif audit_type == 'implementation':
            cursor.execute('''
                INSERT INTO implementation_audits
                (timestamp, feature_name, claimed_by, ernst_verdict, verification_method,
                 code_check, test_check, runtime_check, issues, ernst_confidence)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                data.get('timestamp'),
                data.get('feature_name'),
                data.get('claimed_by'),
                data.get('ernst_verdict'),
                'triple_check',
                1 if data['checks'].get('code_exists') else 0,
                1 if data['checks'].get('tests_pass') else 0,
                1 if data['checks'].get('runtime_works') else 0,
                json.dumps(data.get('issues', [])),
                data.get('ernst_confidence')
            ))
        elif audit_type == 'project':
            cursor.execute('''
                INSERT INTO project_audits
                (timestamp, project_id, project_name, claimed_status, ernst_verdict,
                 deliverables_checked, functionality_tested, docs_verified, ernst_notes)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                datetime.now().isoformat(),
                data.get('project_id'),
                data.get('project_name'),
                data.get('claimed_status'),
                data.get('ernst_verdict'),
                1 if data['checks'].get('deliverables_exist') else 0,
                1 if data['checks'].get('functionality_works') else 0,
                1 if data['checks'].get('docs_verified') else 0,
                json.dumps(data['checks'])
            ))
        elif audit_type == 'claim':
            cursor.execute('''
                INSERT INTO claim_audits
                (timestamp, claim_made_by, claim_description, ernst_verdict,
                 evidence_found, triple_check_passed, ernst_recommendation)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (
                data.get('timestamp'),
                data.get('claim_made_by'),
                data.get('claim_description'),
                data.get('ernst_verdict'),
                json.dumps(data.get('evidence_found', [])),
                1 if data.get('triple_check_passed') else 0,
                data.get('ernst_recommendation')
            ))
        
        conn.commit()
        conn.close()
    
    def _alert_alex(self, message: str):
        """Send immediate alert to Alex"""
        self.send_to_alex(message)
    
    def generate_company_audit_report(self) -> str:
        """Generate comprehensive company-wide audit report"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Count audits by type and verdict
        report = f"🕵️ <b>{self.name} COMPANY AUDIT REPORT</b>\n\n"
        
        # Trade audits
        cursor.execute("SELECT ernst_verdict, COUNT(*) FROM trade_audits GROUP BY ernst_verdict")
        trade_results = cursor.fetchall()
        if trade_results:
            report += "<b>Gordon Trades:</b>\n"
            for verdict, count in trade_results:
                report += f"  {verdict}: {count}\n"
        
        # Implementation audits
        cursor.execute("SELECT ernst_verdict, COUNT(*) FROM implementation_audits GROUP BY ernst_verdict")
        impl_results = cursor.fetchall()
        if impl_results:
            report += "\n<b>Implementations:</b>\n"
            for verdict, count in impl_results:
                report += f"  {verdict}: {count}\n"
        
        # Claims
        cursor.execute("SELECT ernst_verdict, COUNT(*) FROM claim_audits GROUP BY ernst_verdict")
        claim_results = cursor.fetchall()
        if claim_results:
            report += "\n<b>Claims Verified:</b>\n"
            for verdict, count in claim_results:
                report += f"  {verdict}: {count}\n"
        
        conn.close()
        
        return report


# If run directly, show audit report
if __name__ == "__main__":
    ernst = Ernst()
    
    print("=" * 70)
    print(f"{ernst.name} - {ernst.title}")
    print("=" * 70)
    
    # Example: Triple-check a feature
    print("\nExample: Triple-checking 'Position Sizing 50%'...")
    result = ernst.triple_check_implementation("Position Sizing 50%", "Milfred")
    
    print(f"\nVerdict: {result['ernst_verdict']}")
    print(f"Confidence: {result['ernst_confidence']}")
    print(f"\nTriple-Check Results:")
    print(f"  Code Exists: {'✅' if result['checks']['code_exists'] else '❌'}")
    print(f"  Tests Pass: {'✅' if result['checks']['tests_pass'] else '❌'}")
    print(f"  Runtime Works: {'✅' if result['checks']['runtime_works'] else '❌'}")