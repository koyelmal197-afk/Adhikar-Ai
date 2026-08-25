from typing import Dict, Any

class DepartmentMapper:
    """
    Maps citizen queries and keywords to Indian ministries, state departments, and local authorities.
    """
    DEPARTMENTS_MAP = {
        "municipal": {
            "name": "Municipal Corporation / Urban Local Body",
            "pio": "The Public Information Officer, Office of the Municipal Commissioner",
            "keywords": ["road", "pothole", "garbage", "drainage", "sewage", "street light", "ward", "property tax", "illegal construction"]
        },
        "education": {
            "name": "Department of School Education & Literacy",
            "pio": "The Public Information Officer, Office of the District Education Officer (DEO)",
            "keywords": ["school", "teacher", "vacancy", "mid day meal", "scholarship", "cbse", "admissions", "university"]
        },
        "health": {
            "name": "Department of Health & Family Welfare",
            "pio": "The Public Information Officer, Office of the Chief Medical Officer (CMO)",
            "keywords": ["hospital", "doctor", "medicine", "ayushman", "dispensary", "phc", "overcharging"]
        },
        "consumer": {
            "name": "Department of Consumer Affairs / District Consumer Commission",
            "pio": "The Registrar / Public Information Officer, District Consumer Commission",
            "keywords": ["refund", "defective", "warranty", "seller", "e-commerce", "mrp", "adulteration"]
        },
        "revenue": {
            "name": "Revenue & Land Records Department",
            "pio": "The Public Information Officer, Office of the Tehsildar / Sub-Divisional Magistrate (SDM)",
            "keywords": ["land", "patwari", "khasra", "registry", "mutation", "encroachment", "stamp duty"]
        }
    }

    @classmethod
    def map_department(cls, text: str) -> Dict[str, Any]:
        lower = text.lower()
        for key, data in cls.DEPARTMENTS_MAP.items():
            if any(k in lower for k in data["keywords"]):
                return {
                    "category": key.capitalize(),
                    "department_name": data["name"],
                    "pio_designation": data["pio"],
                    "confidence": "High"
                }
        
        return {
            "category": "General Administration",
            "department_name": "Concerned Ministry / Public Authority",
            "pio_designation": "The Central / State Public Information Officer (CPIO / SPIO)",
            "confidence": "Medium"
        }

department_mapper = DepartmentMapper()
