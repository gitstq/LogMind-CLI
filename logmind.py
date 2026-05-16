#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LogMind-CLI 🧠
轻量级智能日志分析与异常检测引擎
Lightweight Intelligent Log Analysis & Anomaly Detection Engine

Author: gitstq
Version: 1.0.0
License: MIT
"""

import argparse
import json
import os
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Any
import gzip

__version__ = "1.0.0"
__author__ = "gitstq"

# ANSI Color Codes
COLORS = {
    'reset': '\033[0m',
    'bold': '\033[1m',
    'red': '\033[91m',
    'green': '\033[92m',
    'yellow': '\033[93m',
    'blue': '\033[94m',
    'magenta': '\033[95m',
    'cyan': '\033[96m',
    'white': '\033[97m',
    'gray': '\033[90m'
}

# Log Level Patterns
LOG_LEVELS = {
    'ERROR': {'pattern': r'\bERROR\b|\bFATAL\b|\bCRITICAL\b', 'color': 'red', 'severity': 4},
    'WARNING': {'pattern': r'\bWARN(?:ING)?\b', 'color': 'yellow', 'severity': 3},
    'INFO': {'pattern': r'\bINFO\b', 'color': 'green', 'severity': 2},
    'DEBUG': {'pattern': r'\bDEBUG\b', 'color': 'gray', 'severity': 1}
}

# Common Log Format Patterns
LOG_PATTERNS = {
    'apache': {
        'pattern': r'^(\S+) \S+ \S+ \[([\w:/]+\s[+-]\d{4})\] "(\S+) (\S+) (\S+)" (\d{3}) (\d+|-)',
        'fields': ['ip', 'timestamp', 'method', 'path', 'protocol', 'status', 'size']
    },
    'nginx': {
        'pattern': r'^(\S+) - \S+ \[([\w:/]+\s[+-]\d{4})\] "(\S+) (\S+) (\S+)" (\d{3}) (\d+)',
        'fields': ['ip', 'timestamp', 'method', 'path', 'protocol', 'status', 'size']
    },
    'syslog': {
        'pattern': r'^(\w{3}\s+\d{1,2}\s+\d{2}:\d{2}:\d{2}) (\S+) (\S+)(?:\[(\d+)\])?: (.+)',
        'fields': ['timestamp', 'host', 'service', 'pid', 'message']
    },
    'json': {
        'pattern': r'^\{.*\}$',
        'fields': ['json']
    }
}

# Common Error Patterns for Anomaly Detection
ANOMALY_PATTERNS = {
    'exception': r'\b(?:Exception|Error|Traceback)\b',
    'timeout': r'\b(?:timeout|timed out|connection refused)\b',
    'memory': r'\b(?:out of memory|memory exhausted|oom)\b',
    'disk': r'\b(?:disk full|no space left|i/o error)\b',
    'auth': r'\b(?:authentication failed|unauthorized|access denied|login failed)\b',
    'sql': r'\b(?:sql error|database error|query failed)\b',
    'http_error': r'\b(?:50[0-9]|40[0-9])\b'
}


def colorize(text: str, color: str) -> str:
    """Add color to text."""
    return f"{COLORS.get(color, '')}{text}{COLORS['reset']}"


def detect_log_format(line: str) -> Optional[str]:
    """Detect the log format from a line."""
    for fmt_name, fmt_config in LOG_PATTERNS.items():
        if re.match(fmt_config['pattern'], line):
            return fmt_name
    return None


def parse_timestamp(ts_str: str, fmt: str = None) -> Optional[datetime]:
    """Parse timestamp string to datetime object."""
    formats = [
        '%d/%b/%Y:%H:%M:%S %z',
        '%Y-%m-%d %H:%M:%S',
        '%Y-%m-%dT%H:%M:%S.%fZ',
        '%Y-%m-%dT%H:%M:%SZ',
        '%b %d %H:%M:%S',
        '%b %d %Y %H:%M:%S'
    ]

    if fmt:
        formats.insert(0, fmt)

    for f in formats:
        try:
            return datetime.strptime(ts_str, f)
        except ValueError:
            continue
    return None


def extract_log_level(line: str) -> Tuple[str, int]:
    """Extract log level from a line."""
    for level, config in LOG_LEVELS.items():
        if re.search(config['pattern'], line, re.IGNORECASE):
            return level, config['severity']
    return 'UNKNOWN', 0


def detect_anomalies(line: str) -> List[str]:
    """Detect anomalies in a log line."""
    anomalies = []
    line_lower = line.lower()

    for anomaly_type, pattern in ANOMALY_PATTERNS.items():
        if re.search(pattern, line, re.IGNORECASE):
            anomalies.append(anomaly_type)

    return anomalies


def read_log_file(filepath: str) -> List[str]:
    """Read log file, handling gzip compression."""
    lines = []
    path = Path(filepath)

    if not path.exists():
        print(colorize(f"❌ Error: File not found: {filepath}", 'red'))
        return lines

    try:
        if filepath.endswith('.gz'):
            with gzip.open(filepath, 'rt', encoding='utf-8', errors='ignore') as f:
                lines = f.readlines()
        else:
            with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                lines = f.readlines()
    except Exception as e:
        print(colorize(f"❌ Error reading file: {e}", 'red'))

    return lines


class LogAnalyzer:
    """Main log analyzer class."""

    def __init__(self):
        self.lines: List[str] = []
        self.parsed_entries: List[Dict] = []
        self.level_counts: Counter = Counter()
        self.anomaly_counts: Counter = Counter()
        self.hourly_distribution: Dict[int, int] = defaultdict(int)
        self.ip_counts: Counter = Counter()
        self.status_counts: Counter = Counter()
        self.top_errors: List[Tuple[str, int]] = []
        self.format_type: Optional[str] = None

    def analyze(self, filepath: str, max_lines: int = None) -> None:
        """Analyze a log file."""
        print(colorize(f"📂 Analyzing: {filepath}", 'cyan'))

        self.lines = read_log_file(filepath)
        total_lines = len(self.lines)

        if max_lines and max_lines < total_lines:
            self.lines = self.lines[-max_lines:]
            print(colorize(f"📊 Processing last {max_lines} lines of {total_lines} total", 'yellow'))
        else:
            print(colorize(f"📊 Processing {total_lines} lines", 'green'))

        # Detect format from first non-empty line
        for line in self.lines:
            line = line.strip()
            if line:
                self.format_type = detect_log_format(line)
                break

        if self.format_type:
            print(colorize(f"🔍 Detected format: {self.format_type.upper()}", 'blue'))

        # Process each line
        for line_num, line in enumerate(self.lines, 1):
            line = line.strip()
            if not line:
                continue

            entry = self._parse_line(line, line_num)
            self.parsed_entries.append(entry)

            # Update statistics
            level, severity = entry.get('level', ('UNKNOWN', 0))
            self.level_counts[level] += 1

            # Hourly distribution
            ts = entry.get('timestamp')
            if ts:
                self.hourly_distribution[ts.hour] += 1

            # IP and status counts for web logs
            if 'ip' in entry:
                self.ip_counts[entry['ip']] += 1
            if 'status' in entry:
                self.status_counts[entry['status']] += 1

            # Anomaly detection
            anomalies = detect_anomalies(line)
            for anomaly in anomalies:
                self.anomaly_counts[anomaly] += 1

        # Calculate top errors
        error_lines = [e['raw'] for e in self.parsed_entries
                      if e.get('level', ('UNKNOWN', 0))[0] in ['ERROR', 'FATAL', 'CRITICAL']]
        self.top_errors = Counter(error_lines).most_common(10)

    def _parse_line(self, line: str, line_num: int) -> Dict:
        """Parse a single log line."""
        entry = {
            'line_num': line_num,
            'raw': line,
            'level': extract_log_level(line),
            'timestamp': None
        }

        # Try to extract timestamp
        ts_patterns = [
            r'\[([\d\-:\/\w\s+]+)\]',
            r'(\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2})',
            r'(\w{3}\s+\d{1,2}\s+\d{2}:\d{2}:\d{2})'
        ]

        for pattern in ts_patterns:
            match = re.search(pattern, line)
            if match:
                ts = parse_timestamp(match.group(1))
                if ts:
                    entry['timestamp'] = ts
                    break

        # Parse based on format
        if self.format_type and self.format_type in LOG_PATTERNS:
            pattern = LOG_PATTERNS[self.format_type]['pattern']
            match = re.match(pattern, line)
            if match:
                fields = LOG_PATTERNS[self.format_type]['fields']
                for i, field in enumerate(fields):
                    if i < len(match.groups()):
                        entry[field] = match.group(i + 1)

        return entry

    def print_summary(self) -> None:
        """Print analysis summary."""
        print("\n" + colorize("=" * 60, 'cyan'))
        print(colorize("📈 ANALYSIS SUMMARY", 'bold'))
        print(colorize("=" * 60, 'cyan'))

        # Log level distribution
        print(colorize("\n📊 Log Level Distribution:", 'bold'))
        total = sum(self.level_counts.values())
        for level in ['ERROR', 'WARNING', 'INFO', 'DEBUG', 'UNKNOWN']:
            count = self.level_counts.get(level, 0)
            if count > 0:
                pct = (count / total) * 100 if total > 0 else 0
                color = LOG_LEVELS.get(level, {}).get('color', 'white')
                bar = '█' * int(pct / 2)
                print(f"  {colorize(level, color):10} {count:8,} ({pct:5.1f}%) {bar}")

        # Anomaly summary
        if self.anomaly_counts:
            print(colorize("\n⚠️  Anomaly Detection:", 'bold'))
            for anomaly, count in self.anomaly_counts.most_common():
                print(f"  {colorize('•', 'yellow')} {anomaly.replace('_', ' ').title():20} {count:6,}")

        # Hourly distribution
        if self.hourly_distribution:
            print(colorize("\n🕐 Hourly Distribution:", 'bold'))
            max_count = max(self.hourly_distribution.values()) if self.hourly_distribution else 1
            for hour in range(24):
                count = self.hourly_distribution.get(hour, 0)
                bar_len = int((count / max_count) * 30) if max_count > 0 else 0
                bar = '█' * bar_len
                print(f"  {hour:02d}:00 {count:6,} {bar}")

        # Top IPs for web logs
        if self.ip_counts:
            print(colorize("\n🌐 Top 10 IP Addresses:", 'bold'))
            for ip, count in self.ip_counts.most_common(10):
                print(f"  {ip:20} {count:6,}")

        # Top HTTP status codes
        if self.status_counts:
            print(colorize("\n📡 HTTP Status Codes:", 'bold'))
            for status, count in sorted(self.status_counts.items()):
                color = 'green' if status.startswith('2') else ('yellow' if status.startswith('3') else 'red')
                print(f"  {colorize(status, color):6} {count:6,}")

        # Top errors
        if self.top_errors:
            print(colorize("\n🔥 Top 10 Frequent Errors:", 'bold'))
            for i, (error, count) in enumerate(self.top_errors, 1):
                preview = error[:80] + '...' if len(error) > 80 else error
                print(f"  {colorize(f'{i}.', 'yellow')} [{count}x] {preview}")

    def export_json(self, output_path: str) -> None:
        """Export analysis results to JSON."""
        result = {
            'metadata': {
                'timestamp': datetime.now().isoformat(),
                'total_lines': len(self.lines),
                'format_detected': self.format_type,
                'version': __version__
            },
            'statistics': {
                'log_levels': dict(self.level_counts),
                'anomalies': dict(self.anomaly_counts),
                'hourly_distribution': dict(self.hourly_distribution),
                'top_ips': dict(self.ip_counts.most_common(20)),
                'status_codes': dict(self.status_counts)
            },
            'top_errors': [
                {'message': msg, 'count': count}
                for msg, count in self.top_errors
            ]
        }

        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(result, f, indent=2, ensure_ascii=False)

        print(colorize(f"\n✅ Results exported to: {output_path}", 'green'))

    def filter_logs(self, level: str = None, pattern: str = None, since: str = None, until: str = None) -> List[Dict]:
        """Filter logs based on criteria."""
        filtered = self.parsed_entries

        if level:
            filtered = [e for e in filtered if e.get('level', ('', 0))[0] == level.upper()]

        if pattern:
            regex = re.compile(pattern, re.IGNORECASE)
            filtered = [e for e in filtered if regex.search(e['raw'])]

        if since:
            since_dt = parse_timestamp(since)
            if since_dt:
                filtered = [e for e in filtered if e.get('timestamp') and e['timestamp'] >= since_dt]

        if until:
            until_dt = parse_timestamp(until)
            if until_dt:
                filtered = [e for e in filtered if e.get('timestamp') and e['timestamp'] <= until_dt]

        return filtered


def print_banner():
    """Print application banner."""
    banner = """
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║   🧠 LogMind-CLI v1.0.0                                   ║
║   Lightweight Intelligent Log Analysis Engine             ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
    """
    print(colorize(banner, 'cyan'))


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description='LogMind-CLI: Intelligent Log Analysis & Anomaly Detection Engine',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s analyze /var/log/nginx/access.log
  %(prog)s analyze app.log --max-lines 1000 --export report.json
  %(prog)s analyze server.log --level ERROR --pattern "timeout"
  %(prog)s filter system.log --since "2026-01-01" --level ERROR
        """
    )

    parser.add_argument('--version', action='version', version=f'%(prog)s {__version__}')
    parser.add_argument('--no-color', action='store_true', help='Disable colored output')

    subparsers = parser.add_subparsers(dest='command', help='Available commands')

    # Analyze command
    analyze_parser = subparsers.add_parser('analyze', help='Analyze a log file')
    analyze_parser.add_argument('file', help='Path to log file')
    analyze_parser.add_argument('--max-lines', type=int, help='Maximum lines to analyze')
    analyze_parser.add_argument('--export', '-o', help='Export results to JSON file')
    analyze_parser.add_argument('--level', help='Filter by log level')
    analyze_parser.add_argument('--pattern', help='Filter by regex pattern')

    # Filter command
    filter_parser = subparsers.add_parser('filter', help='Filter and display log entries')
    filter_parser.add_argument('file', help='Path to log file')
    filter_parser.add_argument('--level', help='Filter by log level (ERROR, WARNING, INFO, DEBUG)')
    filter_parser.add_argument('--pattern', help='Filter by regex pattern')
    filter_parser.add_argument('--since', help='Filter entries since timestamp')
    filter_parser.add_argument('--until', help='Filter entries until timestamp')
    filter_parser.add_argument('--limit', type=int, default=100, help='Maximum entries to display')

    # Stats command
    stats_parser = subparsers.add_parser('stats', help='Show quick statistics')
    stats_parser.add_argument('file', help='Path to log file')
    stats_parser.add_argument('--max-lines', type=int, help='Maximum lines to analyze')

    args = parser.parse_args()

    if args.no_color:
        global COLORS
        COLORS = {k: '' for k in COLORS}

    if not args.command:
        print_banner()
        parser.print_help()
        sys.exit(0)

    if args.command == 'analyze':
        print_banner()
        analyzer = LogAnalyzer()
        analyzer.analyze(args.file, args.max_lines)
        analyzer.print_summary()

        if args.export:
            analyzer.export_json(args.export)

        if args.level or args.pattern:
            filtered = analyzer.filter_logs(level=args.level, pattern=args.pattern)
            print(colorize(f"\n🔍 Filtered Results: {len(filtered)} entries", 'bold'))
            for entry in filtered[:50]:
                level, _ = entry.get('level', ('UNKNOWN', 0))
                color = LOG_LEVELS.get(level, {}).get('color', 'white')
                print(f"  {colorize(f'[{level}]', color)} {entry['raw'][:100]}")

    elif args.command == 'filter':
        print_banner()
        analyzer = LogAnalyzer()
        analyzer.analyze(args.file)
        filtered = analyzer.filter_logs(
            level=args.level,
            pattern=args.pattern,
            since=args.since,
            until=args.until
        )

        print(colorize(f"\n🔍 Found {len(filtered)} matching entries:", 'bold'))
        print(colorize("-" * 80, 'gray'))

        for entry in filtered[:args.limit]:
            level, _ = entry.get('level', ('UNKNOWN', 0))
            color = LOG_LEVELS.get(level, {}).get('color', 'white')
            ts = entry.get('timestamp')
            ts_str = ts.strftime('%Y-%m-%d %H:%M:%S') if ts else 'N/A'
            print(f"{colorize(ts_str, 'gray')} {colorize(f'[{level:8}]', color)} {entry['raw'][:100]}")

        if len(filtered) > args.limit:
            print(colorize(f"\n... and {len(filtered) - args.limit} more entries", 'gray'))

    elif args.command == 'stats':
        print_banner()
        analyzer = LogAnalyzer()
        analyzer.analyze(args.file, args.max_lines)
        analyzer.print_summary()


if __name__ == '__main__':
    main()
