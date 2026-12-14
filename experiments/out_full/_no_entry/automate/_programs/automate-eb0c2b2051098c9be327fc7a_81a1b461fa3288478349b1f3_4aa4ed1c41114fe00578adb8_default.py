import sand3d as s3d


def hinged_storage_box():
    part_d = part_d_body()
    hinge_pin_carrier = carrier(part_d, "hinge_pin_carrier", x=12.68, y=-20.36, z=42.19, ry=90)
    return s3d.assembly("hinged_storage_box", part_d, hinge_pin_carrier)


def carrier(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    hinge_pin_carrier = s3d.at(hinge_pin_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", hinge_pin_carrier, frame, kind="continuous")
    return hinge_pin_carrier


def part_d_body():
    square_insert_piece = s3d.transform(square_insert("part_d_square_insert"), x=0.56, y=1.71, z=17.15)
    lid_piece = s3d.transform(lid("part_d_lid"), x=-0.02, y=-0.04, z=37.11, rx=180, rz=-90)
    box_piece = s3d.transform(box("part_d_box"), x=0.06, y=-0.41, z=22.05)
    return s3d.group("part_d_body", square_insert_piece, lid_piece, box_piece)


def hinge_pin_carrier_body(name):
    piece = s3d.transform(hinge_pin(f"{name}_piece"), z=-12.7)
    return s3d.group(name, piece)


def hinge_pin(name, shaft_d=2.26, shaft_l=30.48, collar_d=3.81, collar_l=5.08):
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(shaft_d), shaft_l, both=True), z=2.54)
    collar = s3d.at(s3d.extrude("collar", s3d.circle(collar_d), collar_l, both=True), z=-15.24)
    return s3d.join(shaft, collar)


def square_insert(name, size=26.16):
    ob = s3d.extrude(name, s3d.rect(size, size), size, both=True)
    return ob


def lid(
    name,
    w=44.47,
    d=40.66,
    h=13.99,
    radius=11.05,
    bevel=2.54,
    crown=20.32,
    ear_d=3.81,
    ear_length=3.35,
    ear_pitch=22.05,
    bore_d=2.29,
):
    cx = -ear_d / 2
    bottom = -h / 2
    rim_top = h / 2 - 2 * bevel
    body = s3d.at(s3d.extrude(name, s3d.rect(d, d, r=radius), rim_top - bottom), x=cx, z=bottom)
    s3d.chamfer(body, bevel, edges="top")
    trim = s3d.at(s3d.box("lower_step", ear_d * 2, d * 2, ear_d), x=cx + d / 2 - bevel + ear_d, z=bottom)
    s3d.cut(body, trim)
    cap = s3d.at(
        s3d.extrude("crown", s3d.rect(crown + 4 * bevel, crown + 4 * bevel), 2 * bevel, taper=45),
        x=cx,
        z=rim_top,
    )
    s3d.join(body, cap)
    hinge_ears(body, w / 2 - ear_d / 2, bottom + ear_d / 2, ear_d, ear_length, ear_pitch, bore_d)
    return body


def hinge_ears(body, x, z, diameter, length, pitch, bore):
    frames = s3d.grid(1, 2, 0, pitch).move(x=x, z=z)
    lug = s3d.extrude("ear", s3d.circle(diameter), length, both=True)
    lug = s3d.at(lug, rx=90)
    web = s3d.at(s3d.extrude("web", s3d.rect(diameter, length), diameter, both=True), x=-diameter / 2)
    s3d.join(lug, web)
    s3d.hole(lug, bore, on=s3d.Frame((0, -length / 2, 0), (0, -1, 0)))
    s3d.join(body, s3d.at(lug, on=frames))


def box(
    name,
    w=40.64,
    d=43.71,
    h=44.09,
    cup_h=35.56,
    wall=5.08,
    floor=4.07,
    corner_r=11.04,
    tab_w=18.54,
    tab_t=2.28,
    eye_d=3.81,
    bore_d=2.3,
):
    cy = (d - w) / 2
    bottom = -h / 2
    body = s3d.at(s3d.extrude(name, s3d.rect(w, w, r=corner_r), cup_h), y=cy, z=bottom)
    s3d.pocket(
        body,
        s3d.rect(w - 2 * wall, w - 2 * wall),
        cup_h - floor,
        on=s3d.Frame((0, cy, bottom + cup_h)),
    )
    eye_z = h / 2 - eye_d / 2
    eye_y = cy - w / 2 - tab_t / 2
    return add_hinge(body, tab_w, tab_t, eye_d, bore_d, eye_y, eye_z, bottom)


def add_hinge(body, width, thickness, diameter, bore_d, y, z, base):
    tab = s3d.at(s3d.extrude("tab", s3d.rect(width, thickness), z - base), y=y, z=base)
    eye = s3d.at(s3d.extrude("eye", s3d.circle(diameter), width, both=True), ry=90, y=y, z=z)
    s3d.join(body, tab, eye)
    s3d.hole(body, bore_d, on=s3d.Frame((width / 2, y, z), normal=(1, 0, 0)), depth=width)
    return body
