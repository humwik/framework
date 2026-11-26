from datetime import date


def get_template_status(is_published):
    if is_published:
        return "Шаблон опубликован, документы можно создавать"
    return "Шаблон на доработке, создание документов недоступно"


def parse_fields_count(text):
    return int(text)


def format_document_title(template_title, created_date):
    return f"{template_title} от {created_date:%d.%m.%Y}"


template_title = "Договор оказания услуг"
fields_count_text = "12"
is_published = True
created_date = date(2026, 9, 15)

fields_count = parse_fields_count(fields_count_text)

print(f"Шаблон: {template_title}")
print(f"Полей для заполнения: {fields_count}")
print(f"Дата: {created_date}")
if fields_count > 10:
    print("Шаблон большой: заполнение займёт больше времени")
print(get_template_status(is_published))
print(format_document_title(template_title, created_date))
