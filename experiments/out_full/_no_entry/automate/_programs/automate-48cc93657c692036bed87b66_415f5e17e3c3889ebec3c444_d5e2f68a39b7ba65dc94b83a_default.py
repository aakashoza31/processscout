import sand3d as s3d


def folding_stand():
    panel = panel_body()
    folding_support = support(panel, "folding_support", x=-0.04, y=48.05, z=168.02, rx=90, ry=33, rz=90)
    return s3d.assembly("folding_stand", panel, folding_support)


def support(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    folding_support = s3d.at(folding_support_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", folding_support, frame, kind="continuous")
    return folding_support


def panel_body():
    stand_panel_piece = stand_panel("stand_panel")
    stand_panel_piece = s3d.transform(stand_panel_piece, x=-0.04, y=55.55, z=84.02, rx=0, ry=0, rz=0)
    return s3d.group("panel", stand_panel_piece)


def folding_support_body(name):
    folding_support_piece = support_bracket(f"{name}_piece")
    folding_support_piece = s3d.transform(folding_support_piece, x=-1.25, y=-100.15, z=0, rx=0, ry=90, rz=90)
    return s3d.group(name, folding_support_piece)


def stand_panel(name):
    return s3d.extrude(name, s3d.rect(132.0, 15.0), 168.0, both=True)


def support_bracket(name, width=132, thickness=2.5, height=200.3, inner_width=78, top=25.3):
    plate = s3d.extrude(name, s3d.rect(width, height), thickness, both=True)
    opening_height = height - top
    opening = s3d.extrude("opening", s3d.rect(inner_width, opening_height), thickness + 2, both=True)
    opening = s3d.at(opening, z=-top / 2, rx=90)
    plate = s3d.at(plate, rx=90)
    return s3d.cut(plate, opening)
