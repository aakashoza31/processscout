import sand3d as s3d


def hinged_display():
    base = base_body()
    display_panel = panel(base, "display_panel", x=0.02, y=31.26, z=12.74, rx=90, ry=45, rz=-90)
    return s3d.assembly("hinged_display", base, display_panel, display_panel=display_panel)


def panel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    display_panel = s3d.at(display_panel_body(name), on=frame)
    s3d.joint(f"{name}_spin", display_panel, frame, kind="continuous")
    return display_panel


def base_body():
    display_base = s3d.transform(
        block("display_base", sx=304.8, sy=213.36, sz=12.7), x=0.02, y=-75.42, z=6.39, rx=0, ry=0, rz=0
    )
    return s3d.group("base", display_base)


def display_panel_body(name):
    display_panel_piece = s3d.transform(
        block(f"{name}_piece", sx=304.8, sy=213.36, sz=2.54), x=-106.68, y=1.27, z=0, rx=0, ry=90, rz=90
    )
    return s3d.group(name, display_panel_piece)


def block(name, sx=304.8, sy=213.36, sz=12.7):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)
