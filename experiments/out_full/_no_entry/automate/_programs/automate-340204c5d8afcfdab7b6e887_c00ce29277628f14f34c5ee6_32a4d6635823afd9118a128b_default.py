import math
import sand3d as s3d


def arbor_press():
    root = part_e_body()
    ram_carriage = carriage(root, "ram_carriage", x=-35.81, y=71.68, z=9.99)
    left_pivot_pin = pivot_pin(root, "left_pivot_pin", x=-109.64, y=19.11, z=375.71, rx=90, ry=-19.42, rz=90)
    tie_link = link(root, "tie_link", x=-83.31, y=-28.86, z=323.86, rx=-90, ry=16.23, rz=90)
    right_pivot_pin = pivot_pin(
        root, "right_pivot_pin", x=75.16, y=19.11, z=375.71, ry=-90, piece_rz=0.07, range=(-21.5, 261)
    )
    ram_link = sliding_spinning_link(ram_carriage, "ram_link", x=147.32, y=-47.82, z=106.42, rx=90, ry=-76.52, rz=-90)
    link_slider = slider(tie_link, "link_slider", z=-269.07, rz=105.29)
    return s3d.assembly(
        "arbor_press", root, ram_carriage, left_pivot_pin, tie_link, right_pivot_pin, ram_link, link_slider
    )


def part_e_body():
    connecting_link_1 = s3d.transform(connecting_link("connecting_link_1"), x=-79.56, y=-21.32, z=349.78, rx=-16.23)
    frame_part = s3d.transform(part_e("part_e"), x=-35.81, y=54.11, z=354.28)
    return s3d.group("part_e_body", connecting_link_1, frame_part)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(ram_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=(0, 232.2))
    return body


def pivot_pin(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, piece_rz=0, range=(-58.7, 223.8)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(pivot_pin_body(name, rz=piece_rz), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=range)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def link(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(tie_link_body(name), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=(0, 276.6))
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def sliding_spinning_link(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(ram_link_body(name), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=(-2.7, 227.3))
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def slider(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(link_slider_body(name), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=(-174.1, 0))
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def ram_carriage_body(name):
    a = s3d.transform(press_ram(f"{name}_press_ram"), y=-12.82, z=120)
    b = s3d.transform(linkage_yoke(f"{name}_linkage_yoke"), x=-25.12, y=-140.81, z=161.3, rx=25)
    return s3d.group(name, a, b)


def pivot_pin_body(name, rz=0):
    a = s3d.transform(rod(f"{name}_piece"), z=-8.75, ry=90, rz=rz)
    return s3d.group(name, a)


def tie_link_body(name):
    a = s3d.transform(rod(f"{name}_piece", d=5.5, length=95), z=-221.57, ry=90, rz=15.29)
    return s3d.group(name, a)


def ram_link_body(name):
    a = s3d.transform(rod(f"{name}_piece", d=5.5, length=70), z=35, ry=90)
    return s3d.group(name, a)


def link_slider_body(name):
    a = s3d.transform(connecting_link(f"{name}_piece"), x=-26.04, y=7.12, z=177.82, ry=90, rz=-15.29)
    return s3d.group(name, a)


def press_ram(name, w=300, d=85, h=260, t=10, web_w=70, eye_d=15, bore_d=6, eye_length=19.75, eye_z=-13.58):
    front = -d / 2 + t * 2.5
    back = d / 2
    neck = web_w / 2 + t / 4
    outline = s3d.poly(
        [
            (-w / 2, back),
            (w / 2, back),
            (w / 2, front),
            (w / 4, front),
            (neck, front - t),
            (-neck, front - t),
            (-w / 4, front),
            (-w / 2, front),
        ]
    )
    foot = s3d.at(s3d.extrude(name, outline, t), z=-h / 2)
    web = rounded_web(web_w, t * 2, h - t, t / 2)
    s3d.at(web, y=front, z=t / 2)
    lip = s3d.at(s3d.extrude("side_lips", s3d.rect(web_w + t / 2, t / 2), h - t, both=True), y=front + t / 4, z=t / 2)
    s3d.join(foot, web, lip)
    return pin_eye(foot, eye_d, bore_d, eye_length, -d / 2 + eye_d / 2, eye_z, front - t)


def rounded_web(width, depth, height, radius):
    return s3d.at(s3d.extrude("upright", s3d.rect(depth, height, r=radius), width, both=True), rx=90, rz=90)


def pin_eye(ob, diameter, bore, length, y, z, root):
    eye = s3d.at(s3d.extrude("eye", s3d.circle(diameter), length, both=True), ry=90, y=y, z=z)
    bridge = s3d.at(s3d.extrude("eye_root", s3d.rect(length, root - y), diameter, both=True), y=(root + y) / 2, z=z)
    s3d.join(ob, eye, bridge)
    return s3d.hole(ob, bore, on=s3d.Frame((length / 2, y, z), normal=(1, 0, 0)), depth=length)


def rod(name, d=5.5, length=17.5):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True), ry=90)


def connecting_link(name, thickness=7.5, width=20, length=70, bore_d=6):
    radius = width / 2
    half_centres = (length - width) / 2
    ob = s3d.extrude(name, s3d.rect(length, width, r=radius), thickness, both=True)
    ob = s3d.at(ob, ry=90)
    face = ob.face("+X")
    s3d.hole(ob, bore_d, on=face.move(y=-half_centres - 2))
    s3d.hole(ob, bore_d, on=face.move(y=half_centres + 2))
    return ob


def part_e(name, w=300, d=90, h=270, t=10, web_pitch=90, web_width=20, radius=442.745, curve_center=464.73, lug_bore=6):
    rail = rail_shape(name, w, d, t)
    rail = s3d.at(rail, z=h / 2 - t)
    lower = s3d.transform(s3d.copy(rail), mirror="z")
    plate = curved_web(name + "_web", web_width, h - 2 * t, d, radius, curve_center)
    plate = s3d.at(plate, x=web_pitch / 2)
    lug = mounting_lug(name + "_lug", t, lug_bore)
    lug = s3d.at(lug, x=web_pitch / 2 + t / 2, y=-d / 2 + t * 1.5, z=2 * t)
    plate = s3d.join(plate, lug)
    twin = s3d.transform(s3d.copy(plate), mirror="x")
    return s3d.join(rail, lower, plate, twin)


def rail_shape(name, w, d, t):
    profile = s3d.poly(
        [
            (-w / 2, -d / 6),
            (-w / 4, -d / 6),
            (-w / 8, -d / 6 - t),
            (w / 8, -d / 6 - t),
            (w / 4, -d / 6),
            (w / 2, -d / 6),
            (w / 2, d / 2),
            (-w / 2, d / 2),
        ]
    )
    return s3d.fillet(s3d.extrude(name, profile, t), t / 2 - 0.01)


def curved_web(name, width, h, d, radius, center):
    end_y = center - math.sqrt(radius**2 - (h / 2) ** 2)
    angle = math.degrees(math.asin(h / 2 / radius))
    profile = s3d.poly(
        [
            (-2 * d / 9, -h / 2),
            (end_y, -h / 2),
            s3d.arc(center=(center, 0), r=radius, start=180 + angle, end=180 - angle),
            (-2 * d / 9, h / 2),
        ]
    )
    plate = s3d.extrude(name, profile, width, both=True)
    plate = s3d.fillet(plate, width / 4 - 0.01)
    return s3d.at(plate, rx=90, rz=90)


def mounting_lug(name, t, bore):
    lug = s3d.extrude(name, s3d.slot(3 * t, 2 * t), t / 2, both=True)
    lug = s3d.hole(lug, bore, on=(-t / 2, 0))
    return s3d.at(lug, rx=90, rz=90)


def linkage_yoke(
    name,
    width=70,
    thickness=15,
    height=120,
    ear_width=10,
    notch_width=20,
    notch_floor=-44,
    crown_height=35,
    crown_radius=5,
    bore=6,
    bore_spacing=104,
):
    end_z = (height - thickness) / 2
    inner_width = width - 2 * ear_width
    body = crown_section(name, inner_width, thickness, notch_floor, crown_height, crown_radius)
    lug = round_lug("outer_lug", ear_width, thickness, -end_z, end_z)
    lug = s3d.at(lug, x=(width - ear_width) / 2)
    twin = s3d.transform(s3d.copy(lug), mirror="x")
    lower_width = (inner_width - notch_width) / 2
    lower = round_lug("lower_lug", lower_width, thickness, -end_z, 0)
    lower = s3d.at(lower, x=(inner_width + notch_width) / 4)
    lower_twin = s3d.transform(s3d.copy(lower), mirror="x")
    body = s3d.join(body, lug, twin, lower, lower_twin)
    return cross_bores(body, bore, bore_spacing, width)


def crown_section(name, length, thickness, floor, top, radius):
    half = thickness / 2
    flat = half - radius
    spring = top - radius
    profile = s3d.poly(
        [
            (-half, floor),
            (half, floor),
            (half, spring),
            s3d.arc(center=(flat, spring), r=radius, start=0, end=90),
            (-flat, top),
            s3d.arc(center=(-flat, spring), r=radius, start=90, end=180),
            (-half, floor),
        ]
    )
    return s3d.at(s3d.extrude(name, profile, length, both=True), rx=90, rz=90)


def round_lug(name, length, diameter, bottom, top):
    r = diameter / 2
    profile = s3d.poly(
        [
            (-r, bottom),
            s3d.arc(center=(0, bottom), r=r, start=180, end=360),
            (r, top),
            s3d.arc(center=(0, top), r=r, start=0, end=180),
            (-r, bottom),
        ]
    )
    return s3d.at(s3d.extrude(name, profile, length, both=True), rx=90, rz=90)


def cross_bores(body, diameter, spacing, width):
    frame = s3d.Frame((width / 2, 0, 0), normal=(1, 0, 0))
    return s3d.hole(body, diameter, on=s3d.grid(1, 2, 0, spacing, on=frame))
