"""Validators for input validation"""
import re
from typing import List, Dict


class Validator:
    """Input validation utilities"""
    
    @staticmethod
    def validate_email(email: str) -> bool:
        """Validate email format"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    @staticmethod
    def validate_phone(phone: str) -> bool:
        """Validate phone number (10-15 digits)"""
        pattern = r'^\d{10,15}$'
        cleaned = phone.replace('-', '').replace(' ', '').replace('+', '')
        return re.match(pattern, cleaned) is not None
    
    @staticmethod
    def validate_amount(amount: float) -> bool:
        """Validate positive amount"""
        try:
            val = float(amount)
            return val > 0
        except (ValueError, TypeError):
            return False
    
    @staticmethod
    def validate_percentage(percentage: float) -> bool:
        """Validate percentage value (0-100)"""
        try:
            val = float(percentage)
            return 0 <= val <= 100
        except (ValueError, TypeError):
            return False
    
    @staticmethod
    def validate_percentages_sum(percentages: Dict[int, float]) -> bool:
        """Validate that percentages sum to 100"""
        total = sum(percentages.values())
        return abs(total - 100) < 0.01
    
    @staticmethod
    def validate_amounts_sum(splits: Dict[int, float], total: float) -> bool:
        """Validate that split amounts sum to total"""
        total_splits = sum(splits.values())
        return abs(total_splits - total) < 0.01
    
    @staticmethod
    def validate_string(value: str, min_length: int = 1, max_length: int = 255) -> bool:
        """Validate string length"""
        return isinstance(value, str) and min_length <= len(value) <= max_length
