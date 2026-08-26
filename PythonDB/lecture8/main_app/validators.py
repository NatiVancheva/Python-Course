from django.core.exceptions import ValidationError

def validate_menu_categories(value):
    allowed_categories = ['Appetizer', 'Main Course', 'Dessert']
    for category in allowed_categories:
        if category not in value:
            raise ValidationError("The menu must include each of the categories 'Appetizers', 'Main Course', 'Desserts'.")