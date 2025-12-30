import sys
import os

# add project root to PYTHONPATH
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.incident_analyzer import IncidentAnalyzer

analyzer = IncidentAnalyzer()
result = analyzer.analyze("1")

print(result)
