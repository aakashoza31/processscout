import math
import sand3d as s3d


def hinged_fixture():
    base = base_body()
    cover_carriage = lid(base, "cover_carriage", x=45.2, y=15.7, z=13.5, rx=-90, ry=-28.35, rz=-90)
    clamp_arm = latch(base, "clamp_arm", x=-40.16, y=15.7, z=13.5, rx=90, ry=-37.1, rz=-90)
    return s3d.assembly("hinged_fixture", base, cover_carriage, clamp_arm)


def lid(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    cover_carriage = s3d.at(cover_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", cover_carriage, frame, kind="continuous")
    return cover_carriage


def latch(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    clamp_arm = s3d.at(clamp_arm_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", clamp_arm, frame, kind="continuous")
    return clamp_arm


def base_body():
    hinge_pin_1 = s3d.transform(rod("hinge_pin_1_piece", d=3.3, length=12), x=49.2, y=15.7, z=13.5)
    hinge_pin_2 = s3d.transform(rod("hinge_pin_2_piece", d=3.3, length=12), x=-23.8, y=15.7, z=13.5)
    pivot_pin = s3d.transform(rod("pivot_pin_piece", d=3.3, length=25), x=-42.3, y=15.7, z=13.5)
    mounting_base_piece = s3d.transform(mounting_base("mounting_base_piece"), x=0.2, y=0.2, z=9, rz=180)
    return s3d.group("base_body", hinge_pin_1, hinge_pin_2, pivot_pin, mounting_base_piece)


def cover_carriage_body(name):
    cover_carriage_piece = s3d.transform(cover_plate(f"{name}_piece"), x=18, z=-32.5, ry=90, rz=-90)
    return s3d.group(name, cover_carriage_piece)


def clamp_arm_body(name):
    clamp_arm_piece = s3d.transform(retaining_clamp(f"{name}_piece"), x=15.68, z=2.32, ry=-90, rz=-90)
    return s3d.group(name, clamp_arm_piece)


def cover_plate(
    name,
    width=85,
    depth=45,
    thick=9,
    hinge_length=65,
    bore=3.3,
    wing_start=-12,
    front=17.5,
    tab_width=15,
    slot_pitch=61,
    kerf=0.76,
    groove_radius=3,
    slot_length=17,
):
    radius = thick / 2
    hinge_y = -depth / 2 + radius
    outline = s3d.poly(
        [
            (hinge_y, -radius),
            (front, -radius),
            (front, radius),
            (hinge_y, radius),
            s3d.arc(center=(hinge_y, 0), r=radius, start=90, end=270),
        ]
    )
    plate = s3d.extrude(name, outline, hinge_length, both=True)
    plate = s3d.at(plate, rx=90, rz=90)
    wing = s3d.extrude("wing", s3d.rect((width - hinge_length) / 2, front - wing_start), thick, both=True)
    wing = s3d.at(wing, x=(width + hinge_length) / 4, y=(front + wing_start) / 2)
    s3d.join(plate, wing, s3d.transform(s3d.copy(wing), mirror="x"))
    add_bore(plate, bore, hinge_length, hinge_y)
    tab = s3d.extrude("tab", s3d.rect(tab_width, depth / 2 - front, r=1), groove_radius)
    s3d.join(plate, s3d.at(tab, y=(front + depth / 2) / 2, z=-radius))
    saw_slots(plate, slot_pitch, kerf, groove_radius, slot_length, front, thick)
    engrave(plate, "60 mm", 12, 0, 6, radius)
    engrave(plate, "BEAD CUTTING GUIDE", 4, 0, -8, radius)
    return plate


def add_bore(plate, diameter, length, y):
    s3d.hole(plate, diameter, on=s3d.Frame((-length / 2, y, 0), normal=(-1, 0, 0)), depth=length)


def saw_slots(plate, pitch, kerf, radius, length, front, thick):
    half = kerf / 2
    top = thick / 2
    shoulder = top - radius
    profile = s3d.poly(
        [
            (-half - radius, top),
            s3d.arc(center=(-half - radius, shoulder), r=radius, start=90, end=0),
            (-half, -top),
            (half, -top),
            (half, shoulder),
            s3d.arc(center=(half + radius, shoulder), r=radius, start=180, end=90),
        ]
    )
    tool = s3d.extrude("saw_slot", profile, length)
    tool = s3d.at(tool, rx=90, y=front)
    s3d.cut(plate, s3d.at(tool, on=s3d.grid(2, 1, pitch)))


def engrave(plate, words, size, x, y, top):
    tool = s3d.extrude("engraving", s3d.text(words, size), 1)
    s3d.cut(plate, s3d.at(tool, x=x, y=y, z=top - 1))


def rod(name, d=3.3, length=12):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True), ry=90)


def retaining_clamp(
    name,
    w=25,
    d=40,
    h=9,
    lug_length=15,
    bore=7,
    pin=3.3,
    small=1.4,
    small_pitch=7.1,
    seat_d=14.14,
    seat_depth=1,
    origin_shift=0.1768,
):
    cx = -origin_shift
    cy = -origin_shift
    shoulder = cy - d / 2 + h
    body = s3d.at(s3d.extrude(name, s3d.rect(w, d - h), h, both=True), x=cx, y=(shoulder + cy + d / 2) / 2)
    body = add_lug(body, cx - w / 2 + lug_length / 2, shoulder - h / 2, lug_length, h, pin)
    body = bottom_bores(body, cx, cy - 1, -h / 2, bore, small, h * 2 / 3, small_pitch, lug_length / 2)
    body = retaining_seat(body, cx + w / 2 - h - 1, cy + d / 4, seat_d, seat_depth, h, w)
    return body


def add_lug(ob, x, y, length, diameter, pin):
    lug = s3d.at(s3d.extrude("lug", s3d.circle(diameter), length, both=True), x=x, y=y, ry=90)
    bridge = s3d.at(s3d.extrude("bridge", s3d.rect(length, diameter / 2), diameter, both=True), x=x, y=y + diameter / 4)
    ob = s3d.join(ob, lug, bridge)
    return s3d.hole(ob, pin, on=s3d.Frame((x - length / 2, y, 0), normal=(-1, 0, 0)), depth=length)


def bottom_bores(ob, x, y, z, bore, small, depth, pitch, offset):
    ob = s3d.hole(ob, bore, on=s3d.Frame((x, y, z), normal=(0, 0, -1)), depth=depth)
    frames = s3d.grid(1, 2, 0, pitch, on=s3d.Frame((x - offset, y + 13, z), normal=(0, 0, -1)))
    return s3d.hole(ob, small, on=frames, depth=depth)


def retaining_seat(ob, x, y, diameter, depth, height, extension):
    q = diameter / 2 / math.sqrt(2)
    outline = s3d.poly(
        [
            s3d.arc(center=(x, y), r=diameter / 2, start=135, end=315),
            (x + extension, y - q + extension),
            (x + extension, y + extension),
            (x - q + extension, y + q + extension),
        ]
    )
    return s3d.pocket(ob, outline, depth=depth, on=s3d.Frame((0, 0, height / 2)))


def mounting_base(
    name,
    w=110,
    d=40,
    h=18,
    lug_d=9,
    lug_length=10,
    bore_d=3.3,
    middle_x=25,
    groove_a=2.4,
    groove_b=3.2,
    mount_d=7,
    first_groove=6.8,
    second_groove=13.4,
    rear_step=1,
):
    rear = -d / 2 + lug_d
    profile = s3d.poly(
        [
            (-d / 2, -h / 2),
            (d / 2, -h / 2),
            (d / 2, 0),
            (second_groove + groove_b, 0),
            (second_groove + groove_b, -groove_b),
            (second_groove, -groove_b),
            (second_groove, 0),
            (first_groove + groove_a, 0),
            (first_groove + groove_a, -groove_a),
            (first_groove, -groove_a),
            (first_groove, 0),
            (rear, 0),
            (rear, -rear_step),
            (-d / 2, -rear_step),
        ]
    )
    base = s3d.extrude(name, profile, w, on=s3d.Frame((-w / 2, 0, 0), normal=(1, 0, 0)))
    end_frames = s3d.grid(2, 1, w - lug_length)
    ear = hinge_ear(lug_d, lug_length, rear_step)
    ears = s3d.at(ear, on=end_frames, y=-d / 2 + lug_d / 2, z=lug_d / 2)
    s3d.join(base, ears)
    middle = s3d.at(hinge_ear(lug_d, lug_length, rear_step), x=middle_x, y=-d / 2 + lug_d / 2, z=lug_d / 2)
    s3d.join(base, middle)
    drill_ears(base, w, lug_d, bore_d, -d / 2 + lug_d / 2)
    s3d.hole(base, mount_d, on=s3d.Frame((w / 2 - lug_length - mount_d / 2 + rear_step, -rear_step, 0)), depth=h / 3)
    return base


def hinge_ear(d, length, step):
    cap = s3d.extrude("ear", s3d.circle(d), length, both=True)
    s3d.at(cap, ry=90)
    foot = s3d.extrude("ear_foot", s3d.rect(length, d), d / 2 + step)
    s3d.at(foot, z=-d / 2 - step)
    return s3d.join(cap, foot)


def drill_ears(base, w, d, bore, y):
    s3d.hole(base, bore, on=s3d.Frame((w / 2, y, d / 2), normal=(1, 0, 0)), depth=w)
