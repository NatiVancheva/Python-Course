from datetime import datetime
import json
from django.db import models
from django.core.exceptions import ValidationError

class UnixTimeStampField(models.DateTimeField):
    def from_db_value(self, value, expression, connection):
        if value is None:
            return None
        return datetime.fromtimestamp(value)
    
    def to_python(self, value):
        if isinstance(value, datetime):
            return value
        if value is None:
            return None
        return datetime.fromtimestamp(value)
    
    def get_prep_value(self, value):
        if value is None:
            return None
        return int(value.timestamp())
    
    def validate(self, value):
        if value is None:
            return
        if not isinstance(value, datetime):
            raise ValidationError(f"Value must be a datetime object, got {type(value)}")
    
class JsonTextField(models.TextField):
    
    def to_python(self, value):
        if isinstance(value, dict):
            return value
        if value is None:
            return None
        
        return json.loads(value)
    
    def get_prep_value(self, value):
        if value is None:
            return None
        import json
        return json.dumps(value)
    
class PositiveIntegerField(models.IntegerField):
    def validate(self, value):
        if value < 0:
            raise ValidationError(f"Value must be a positive integer")
        super().validate(value, model_instance=None)

class LowerCaseCharField(models.CharField):
    def __init__(self, enforce_lower=True, *args, **kwargs):
        self.enforce_lower = enforce_lower
        super().__init__(*args, **kwargs)
        
    def deconstruct(self):
        name, path, args, kwargs = super().deconstruct()
        kwargs['enforce_lower'] = self.enforce_lower
        return name, path, args, kwargs
    
class BooleanChoiceField(models.BooleanField):
    def __init__(self, *args, **kwargs):
        kwargs['choices'] = ((True, 'Available'), (False, 'Not Available'))
        kwargs['default'] = True
        super().__init__(*args, **kwargs)

class HexField(models.CharField):
    def __init__(self, *args, **kwargs):
        kwargs['max_length'] = 8
        super().__init__(*args, **kwargs)
    
    def db_type(self, connection):
        return 'INTEGER'
    
    def get_prep_value(self, value):
        if value is None:
            return None
        return int(value, 16)
    
    def from_db_value(self, value, expression, connection):
        if value is None:
            return None
        return format(value, 'x')
    
    def validate(self, value):
        if not isinstance(value, str) or len(value) != 8 or not all(c in '0123456789abcdefABCDEF' for c in value):
            raise ValidationError(f"Value must be a valid 8-character hexadecimal string")
        super().validate(value, model_instance=None)      