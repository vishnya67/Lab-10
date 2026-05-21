def make_html_tag(tag_name, content, **attributes):
    atr = ''
    for key, value in attributes.items():
        atr += f' {key}="{value}"'
    return f"<{tag_name}{atr}>{content}</{tag_name}>"
print(make_html_tag('p', 'Hello World'))