info_button = """<button class="panzoom-info panzoom-button">
    <svg class="panzoom-icon" viewBox="0 0 512 512" xmlns="http://www.w3.org/2000/svg">
        <path d="M464 256A208 208 0 1 0 48 256a208 208 0 1 0 416 0zM0 256a256 256 0 1 1 512 0A256 256 0 1 1 0 256zm169.8-90.7c7.9-22.3 29.1-37.3 52.8-37.3l58.3 0c34.9 0 63.1 28.3 63.1 63.1c0 22.6-12.1 43.5-31.7 54.8L280 264.4c-.2 13-10.9 23.6-24 23.6c-13.3 0-24-10.7-24-24l0-13.5c0-8.6 4.6-16.5 12.1-20.8l44.3-25.4c4.7-2.7 7.6-7.7 7.6-13.1c0-8.4-6.8-15.1-15.1-15.1l-58.3 0c-3.4 0-6.4 2.1-7.5 5.3l-.4 1.2c-4.4 12.5-18.2 19-30.6 14.6s-19-18.2-14.6-30.6l.4-1.2zM224 352a32 32 0 1 1 64 0 32 32 0 1 1 -64 0z"></path>
    </svg>
</button>"""

reset_button = """<button class="panzoom-reset panzoom-button">
    <svg class="panzoom-icon" viewBox="0 0 512 512" xmlns="http://www.w3.org/2000/svg">
        <path d="M125.7 160l50.3 0c17.7 0 32 14.3 32 32s-14.3 32-32 32L48 224c-17.7 0-32-14.3-32-32L16 64c0-17.7 14.3-32 32-32s32 14.3 32 32l0 51.2L97.6 97.6c87.5-87.5 229.3-87.5 316.8 0s87.5 229.3 0 316.8s-229.3 87.5-316.8 0c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0c62.5 62.5 163.8 62.5 226.3 0s62.5-163.8 0-226.3s-163.8-62.5-226.3 0L125.7 160z"></path>
    </svg>
</button>"""

max_button = """<button class="panzoom-max panzoom-button">
    <svg class="panzoom-icon" viewBox="0 0 448 512" xmlns="http://www.w3.org/2000/svg">
        <path d="M32 32C14.3 32 0 46.3 0 64l0 96c0 17.7 14.3 32 32 32s32-14.3 32-32l0-64 64 0c17.7 0 32-14.3 32-32s-14.3-32-32-32L32 32zM64 352c0-17.7-14.3-32-32-32s-32 14.3-32 32l0 96c0 17.7 14.3 32 32 32l96 0c17.7 0 32-14.3 32-32s-14.3-32-32-32l-64 0 0-64zM320 32c-17.7 0-32 14.3-32 32s14.3 32 32 32l64 0 0 64c0 17.7 14.3 32 32 32s32-14.3 32-32l0-96c0-17.7-14.3-32-32-32l-96 0zM448 352c0-17.7-14.3-32-32-32s-32 14.3-32 32l0 64-64 0c-17.7 0-32 14.3-32 32s14.3 32 32 32l96 0c17.7 0 32-14.3 32-32l0-96z"></path>
    </svg>
</button>"""

min_button = """<button class="panzoom-min panzoom-button panzoom-hidden">
    <svg class="panzoom-icon" viewBox="0 0 448 512" xmlns="http://www.w3.org/2000/svg">
        <path d="M160 64c0-17.7-14.3-32-32-32s-32 14.3-32 32l0 64-64 0c-17.7 0-32 14.3-32 32s14.3 32 32 32l96 0c17.7 0 32-14.3 32-32l0-96zM32 320c-17.7 0-32 14.3-32 32s14.3 32 32 32l64 0 0 64c0 17.7 14.3 32 32 32s32-14.3 32-32l0-96c0-17.7-14.3-32-32-32l-96 0zM352 64c0-17.7-14.3-32-32-32s-32 14.3-32 32l0 96c0 17.7 14.3 32 32 32l96 0c17.7 0 32-14.3 32-32s-14.3-32-32-32l-64 0 0-64zM320 320c-17.7 0-32 14.3-32 32l0 96c0 17.7 14.3 32 32 32s32-14.3 32-32l0-64 64 0c17.7 0 32-14.3 32-32s-14.3-32-32-32l-96 0z"></path>
    </svg>
</button>"""

def _control_button(css_class, label, view_box, path):
    return f"""<button type="button" class="{css_class} panzoom-button" title="{label}" aria-label="{label}">
    <svg class="panzoom-icon" viewBox="{view_box}" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
        <path d="{path}"></path>
    </svg>
</button>"""

# Placed on a 3x3 grid by the css, the reset button goes in the centre
control_buttons = "\n".join([
    _control_button("panzoom-pan-up", "Pan up", "0 0 448 512", "M201.4 105.4c12.5-12.5 32.8-12.5 45.3 0l192 192c12.5 12.5 12.5 32.8 0 45.3s-32.8 12.5-45.3 0L224 173.3 54.6 342.6c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3l192-192z"),
    _control_button("panzoom-zoom-in", "Zoom in", "0 0 512 512", "M416 208c0 45.9-14.9 88.3-40 122.7l126.6 126.7c12.5 12.5 12.5 32.8 0 45.3s-32.8 12.5-45.3 0L330.7 376c-34.4 25.1-76.8 40-122.7 40C93.1 416 0 322.9 0 208S93.1 0 208 0s208 93.1 208 208m-208-96c-13.3 0-24 10.7-24 24v48h-48c-13.3 0-24 10.7-24 24s10.7 24 24 24h48v48c0 13.3 10.7 24 24 24s24-10.7 24-24v-48h48c13.3 0 24-10.7 24-24s-10.7-24-24-24h-48v-48c0-13.3-10.7-24-24-24"),
    _control_button("panzoom-pan-left", "Pan left", "0 0 320 512", "M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"),
    reset_button,
    _control_button("panzoom-pan-right", "Pan right", "0 0 320 512", "M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"),
    _control_button("panzoom-pan-down", "Pan down", "0 0 448 512", "M201.4 406.6c12.5 12.5 32.8 12.5 45.3 0l192-192c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0L224 338.7 54.6 169.4c-12.5-12.5-32.8-12.5-45.3 0s-12.5 32.8 0 45.3l192 192z"),
    _control_button("panzoom-zoom-out", "Zoom out", "0 0 512 512", "M416 208c0 45.9-14.9 88.3-40 122.7l126.6 126.7c12.5 12.5 12.5 32.8 0 45.3s-32.8 12.5-45.3 0L330.7 376c-34.4 25.1-76.8 40-122.7 40C93.1 416 0 322.9 0 208S93.1 0 208 0s208 93.1 208 208m-280-24c-13.3 0-24 10.7-24 24s10.7 24 24 24h144c13.3 0 24-10.7 24-24s-10.7-24-24-24z"),
])

def create_info_box(config):
    always_hint = config.get("always_show_hint",False)
    key = config.get("key")
    hint_location = config.get("hint_location", "bottom")

    if hint_location == "top":
        css_class = "panzoom-info-box panzoom-info-box-top"
    else:
        css_class = "panzoom-info-box panzoom-info-box-bottom"
    
    if not always_hint:
        css_class += " panzoom-hidden"
    
    if key == "alt":
        hint_message = 'Hold "Alt" / "Option" to enable pan &amp; zoom'
    elif key == "ctrl":
        hint_message = 'Hold "Ctrl" to enable pan &amp; zoom'
    elif key == "shift":
        hint_message = 'Hold "Shift" to enable pan &amp; zoom'
    else:
        hint_message = 'Use mouse to pan and zoom'
    return f"""<div class="{css_class}">
{hint_message}
</div>"""

def create_panzoom_box(config, id):

    always_hint = config.get("always_show_hint",False)
    key = config.get("key")
    hint_location = config.get("hint_location", "bottom")

    if hint_location == "top":
        nav_class = "panzoom-nav panzoom-top-nav"
        placeholder_info_top = create_info_box(config=config)
        placeholder_info_bottom = ""
    elif hint_location == "disabled":
        nav_class = "panzoom-nav"
        placeholder_info_top = ""
        placeholder_info_bottom = ""
    else:
        nav_class = "panzoom-nav"
        placeholder_info_top = ""
        placeholder_info_bottom = create_info_box(config=config)

    nav_buttons = ""

    if not always_hint:
        nav_buttons += info_button
    if hint_location == "top" and always_hint:
        nav_class += " panzoom-nav-infobox-top"

    box_class = "panzoom-box"
    controls = ""

    if config.get("controls",True):
        # the reset button is part of the controls
        box_class += " panzoom-has-controls"
        controls = f"""<div class="panzoom-controls">
    {control_buttons}
    </div>"""
    else:
        nav_buttons += reset_button

    if config.get("full_screen",False):
        nav_buttons += max_button + min_button

    nav = ""
    if nav_buttons:
        nav = f"""<nav class="{nav_class}">
    {nav_buttons}
    </nav>"""

    return f"""<div class="{box_class}" data-key="{key}" id="{"panzoom" + str(id)}" oncontextmenu="return false;">
    {placeholder_info_top}
    {nav}
    \\1 
    {controls}
    {placeholder_info_bottom}
</div>"""
