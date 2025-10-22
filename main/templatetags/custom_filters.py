from django import template
from main.models import Attraction

register = template.Library()

@register.filter
def instance_of(obj, class_path):
    components = class_path.split(".")
    mod = __import__(".".join(components[:-1]), fromlist=[components[-1]])
    cls = getattr(mod, components[-1])
    return isinstance(obj, cls)
