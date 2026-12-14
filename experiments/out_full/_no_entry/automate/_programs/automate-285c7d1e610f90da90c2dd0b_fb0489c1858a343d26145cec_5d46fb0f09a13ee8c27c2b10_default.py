import sand3d as s3d


def framed_panel_assembly():
    panel_structure = panel_structure_body()
    pivoting_rail = support_rail(panel_structure, "pivoting_rail", x=-273.42, y=-41.14, z=1201.42, ry=90)
    return s3d.assembly("framed_panel_assembly", panel_structure, pivoting_rail)


def support_rail(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pivoting_rail = s3d.at(pivoting_rail_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", pivoting_rail, frame, kind="continuous")
    return pivoting_rail


def panel_structure_body():
    mounting_rail_2 = s3d.transform(mounting_rail("mounting_rail_2_piece"), x=-274.52, y=-6.36, z=714.02)
    backing_plate_piece = s3d.transform(backing_plate("backing_plate"), x=-276.69, y=-28.44, z=701.91)
    mounting_rail_3 = s3d.transform(mounting_rail("mounting_rail_3_piece"), x=-276.52, y=-5.27, z=413.73)
    frame_piece = s3d.transform(frame("frame"), x=-273.42, y=6.48, z=718.82)
    mounting_rail_4 = s3d.transform(mounting_rail("mounting_rail_4_piece"), x=-272.96, y=-6.21, z=1015.42)
    mounting_rail_5 = s3d.transform(mounting_rail("mounting_rail_5_piece"), x=-273.69, y=-6.49, z=867.41)
    mounting_rail_6 = s3d.transform(mounting_rail("mounting_rail_6_piece"), x=-273.25, y=-6.03, z=563.98)
    face_panel_piece = s3d.transform(face_panel("face_panel"), x=-273.42, y=60.46, z=718.82)
    mounting_rail_7 = s3d.transform(mounting_rail("mounting_rail_7_piece"), x=276.5, y=-6.02, z=38.1)
    return s3d.group(
        "panel_structure",
        mounting_rail_2,
        backing_plate_piece,
        mounting_rail_3,
        frame_piece,
        mounting_rail_4,
        mounting_rail_5,
        mounting_rail_6,
        face_panel_piece,
        mounting_rail_7,
    )


def pivoting_rail_body(name):
    piece = s3d.transform(mounting_rail(f"{name}_piece"), x=38.1, y=34.92, ry=90)
    return s3d.group(name, piece)


def mounting_rail(name, length=1270, width=120.65, height=76.2):
    web_length = length - 50.8
    end_t = (length - web_length) / 2
    wall = width - 95.25
    web = s3d.extrude("web", s3d.rect(web_length, wall), height, both=True)
    web = s3d.at(web, y=-(width / 2 - wall / 2))
    end = s3d.extrude("end", s3d.rect(end_t, width), height, both=True)
    left = s3d.at(s3d.copy(end), x=-(length / 2 - end_t / 2))
    right = s3d.at(end, x=length / 2 - end_t / 2)
    s3d.join(web, left, right)
    return web


def backing_plate(name, w=1144.45, t=12.7, h=889, notch_w=609.6, notch_h=69.85, hole_d=50.8):
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, h), t, both=True), rx=90)
    notch = s3d.at(
        s3d.extrude("notch", s3d.rect(notch_w, notch_h), t * 2, both=True),
        rx=90,
        z=-h / 2 + notch_h / 2,
    )
    plate = s3d.cut(plate, notch)
    s3d.hole(plate, hole_d, on=s3d.bbox(plate, "+Y"))
    return plate


def frame(name, w=1219.2, d=95.25, h=965.2):
    rail = (h - 863.6) / 2
    base = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    opening_h = h - 2 * rail
    left = s3d.at(s3d.extrude("opening", s3d.rect(381, d * 2), opening_h, both=True), x=-368.3)
    right = s3d.at(s3d.extrude("opening", s3d.rect(381, d * 2), opening_h, both=True), x=368.3)
    center = s3d.extrude("opening", s3d.rect(254, d * 2), opening_h, both=True)
    s3d.cut(base, left, right, center)
    return base


def face_panel(name):
    return s3d.extrude(name, s3d.rect(1270.0, 12.7), 965.2, both=True)
