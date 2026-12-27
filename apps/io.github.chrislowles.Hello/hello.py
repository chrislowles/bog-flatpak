#!/usr/bin/env python3
import sys
import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")
from gi.repository import Adw, Gtk

VERSION = "1.0.0"


def on_activate(app):
    header = Adw.HeaderBar()
    page = Adw.StatusPage(
        title="Hello from bog-flatpak",
        description=f"Version {VERSION}",
    )
    view = Adw.ToolbarView(content=page)
    view.add_top_bar(header)
    Adw.ApplicationWindow(
        application=app,
        title="bog Hello",
        content=view,
        default_width=420,
        default_height=320,
    ).present()


app = Adw.Application(application_id="io.github.chrislowles.Hello")
app.connect("activate", on_activate)
sys.exit(app.run(sys.argv))
