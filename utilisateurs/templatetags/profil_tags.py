from django import template

register = template.Library()


@register.filter
def split_tags(value):
    if not value:
        return []

    value = str(value).replace(';', ',').replace('\n', ',')

    return [
        element.strip()
        for element in value.split(',')
        if element.strip()
    ]