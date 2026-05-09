def load_template(template_path):

    with open(template_path, "r", encoding="utf-8") as file:

        return file.read()


def personalize_message(template, name, reminder):

    return template.format(
        name=name,
        reminder=reminder
    )