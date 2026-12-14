import math
import sand3d as s3d


def shaft_slider():
    fixed_guide = fixed_guide_body()
    shaft_carriage = carriage(fixed_guide, "shaft_carriage", x=0.02, y=-3.18, z=12.35, ry=-90)
    return s3d.assembly("shaft_slider", fixed_guide, shaft_carriage, shaft_carriage=shaft_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    shaft_carriage = s3d.at(shaft_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", shaft_carriage, frame, kind="prismatic", range=(-10.2, 10.2))
    return shaft_carriage


def fixed_guide_body():
    guide_housing_piece = s3d.transform(guide_housing("fixed_guide_guide_housing"), x=11.93, y=4.56, z=8.5, rx=180)
    guide_cover_piece = s3d.transform(guide_cover("fixed_guide_guide_cover"), x=12.03, y=-3.54, z=9.77)
    return s3d.group("fixed_guide", guide_housing_piece, guide_cover_piece)


def shaft_carriage_body(name):
    dowel_pin_piece = s3d.transform(dowel_pin(f"{name}_dowel_pin"), x=1.01, y=3.77, z=-48.43, ry=90)
    sliding_shaft_piece = s3d.transform(sliding_shaft(f"{name}_sliding_shaft"), ry=90)
    split_shaft_collar_piece = s3d.transform(
        split_shaft_collar(f"{name}_split_shaft_collar"), y=-0.04, z=-48.26, rx=90, rz=90
    )
    return s3d.group(name, dowel_pin_piece, sliding_shaft_piece, split_shaft_collar_piece)


def dowel_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(1.02), 11.43, both=True))


def sliding_shaft(name):
    return s3d.at(s3d.extrude(name, s3d.circle(5.08), 101.6, both=True), ry=90)


def split_shaft_collar(
    name,
    outer_d=10.16,
    bore_d=5.08,
    width=5.08,
    slot_bottom=-0.82,
    slot_top=1.01,
    screw_d=1.02,
    screw_x=3.81,
    screw_y=-0.17,
    rim_r=0.61,
    axis_x=0.04,
    relief_x=2.87,
    lower_d=0.52,
    upper_d=0.54,
    upper_z=0.94,
):
    body = s3d.extrude(name, s3d.circle(outer_d), width, both=True)
    body = round_rims(body, rim_r)
    body = s3d.at(body, rx=90, x=axis_x)
    s3d.hole(body, bore_d, on=s3d.Frame((axis_x, -width / 2, 0), normal=(0, -1, 0)))
    split_collar(body, outer_d, width, slot_bottom, slot_top)
    s3d.hole(body, screw_d, on=s3d.Frame((screw_x, screw_y, outer_d / 2)))
    relief_bore(body, lower_d, relief_x, slot_bottom, width)
    relief_bore(body, upper_d, relief_x, upper_z, width)
    return body


def round_rims(body, radius):
    return s3d.fillet(body, radius, edges="top bottom")


def split_collar(body, diameter, width, bottom, top):
    tool = s3d.at(s3d.box("split", diameter, width * 2, top - bottom), x=diameter / 2, z=bottom)
    return s3d.cut(body, tool)


def relief_bore(body, diameter, x, z, width):
    return s3d.hole(body, diameter, on=s3d.Frame((x, -width / 2, z), normal=(0, -1, 0)))


def guide_housing(
    name,
    length=54.91,
    width=8.27,
    height=17.05,
    corner_d=6.13,
    tongue_length=3.36,
    tongue_width=3.02,
    tongue_height=4.48,
    tongue_y=0.25,
    tongue_z=2.67,
    opening_width=1.84,
    opening_height=3.10,
    opening_y=0.29,
    opening_z=2.84,
):
    body = s3d.extrude(name, s3d.rect(height, width, r=corner_d / 2), length - tongue_length, both=True)
    body = s3d.at(body, ry=90, x=tongue_length / 2)
    tongue = end_tongue(
        tongue_length,
        tongue_width,
        tongue_height,
        opening_width,
        opening_height,
        opening_y - tongue_y,
        opening_z - tongue_z,
    )
    tongue = s3d.at(tongue, ry=90, x=-length / 2, y=tongue_y, z=tongue_z)
    return s3d.join(body, tongue)


def end_tongue(length, width, height, opening_width, opening_height, offset_y, offset_z):
    tongue = s3d.extrude("tongue", s3d.rect(height, width), length)
    s3d.pocket(
        tongue,
        s3d.rect(opening_height, opening_width),
        on=tongue.face("top").move(x=-offset_z, y=offset_y),
    )
    return tongue


def guide_cover(
    name,
    length=45.73,
    width=7.93,
    height=13.97,
    bore_d=5.08,
    main_length=42.58,
    bore_y=0.37,
    bore_z=2.58,
    tongue_bottom=-5.63,
    tongue_top=-2.04,
    tongue_y=0.92,
    tongue_width=2.88,
    socket_width=1.80,
    socket_bottom=-5.14,
    socket_top=-2.40,
):
    extension = length - main_length
    body = s3d.extrude(name, s3d.rect(main_length, width), height, both=True)
    body = s3d.at(body, x=extension / 2)
    body = round_roof(body, bore_d / 2)
    body = axial_bore(body, bore_d, bore_y, bore_z, length)
    tongue = locating_tab(extension, tongue_width, tongue_bottom, tongue_top, socket_width, socket_bottom, socket_top)
    tongue = s3d.at(tongue, x=-length / 2 + extension / 2, y=tongue_y)
    return s3d.join(body, tongue)


def round_roof(body, radius):
    return s3d.fillet(body, radius, edges="top")


def axial_bore(body, diameter, y, z, length):
    return s3d.hole(body, diameter, on=s3d.Frame((-length / 2, y, z), normal=(-1, 0, 0)))


def locating_tab(length, width, bottom, top, socket_width, socket_bottom, socket_top):
    tab = s3d.at(s3d.extrude("tab", s3d.rect(length, width), top - bottom), z=bottom)
    return s3d.pocket(
        tab,
        s3d.rect(socket_top - socket_bottom, socket_width),
        on=s3d.Frame((-length / 2, 0, (socket_top + socket_bottom) / 2), normal=(-1, 0, 0)),
        depth=length,
    )
