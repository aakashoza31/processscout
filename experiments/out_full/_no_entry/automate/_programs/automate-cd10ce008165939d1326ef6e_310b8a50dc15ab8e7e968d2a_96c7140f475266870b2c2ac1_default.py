import math
import sand3d as s3d


def retractable_grapple():
    claw_head = claw_head_body()
    grip_housing = housing(claw_head, "grip_housing", x=0.02, y=-32.85, z=18.76, rx=90)
    return s3d.assembly("retractable_grapple", claw_head, grip_housing, grip_housing=grip_housing)


def housing(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    grip_housing = s3d.at(grip_housing_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", grip_housing, frame, kind="prismatic", range=(-52.7, 0))
    return grip_housing


def claw_head_body():
    grappling_claw_piece = grappling_claw("claw_head_piece")
    grappling_claw_piece = s3d.transform(grappling_claw_piece, x=0.02, y=14.69, z=18.76, rx=0, ry=0, rz=0)
    return s3d.group("claw_head", grappling_claw_piece)


def grip_housing_body(name):
    handle_housing_piece = handle_housing(f"{name}_piece")
    handle_housing_piece = s3d.transform(handle_housing_piece, x=0, y=0, z=-6.52, rx=-90, ry=0, rz=0)
    return s3d.group(name, handle_housing_piece)


def grappling_claw(
    name,
    width=25.55,
    length=69,
    shaft_d=5,
    shaft_l=18,
    finger_r=14.1,
    stem_d=3.54,
    stem_r=12.33,
    tip_d=6.61,
    tip_r=13.88,
    tip_l=5,
    web_start=-14.5,
    shoulder=19.5,
    neck_r=16.23,
    neck_d=11.33,
    flat=1.2,
):
    handle = s3d.at(s3d.cylinder(name, shaft_d, shaft_l), z=web_start - shaft_l)
    cap = s3d.at(s3d.sphere("cap", shaft_d), z=-length / 2)
    s3d.join(handle, cap)
    finger = tapered_finger(finger_r, web_start, shoulder, shaft_d)
    fingers = s3d.at(finger, on=s3d.ring(4, 0), z=shoulder)
    s3d.join(handle, fingers)
    neck = s3d.cylinder("neck", neck_d, tip_l)
    necks = s3d.at(neck, on=s3d.ring(4, neck_r, start=45), z=shoulder)
    stem = s3d.cylinder("stem", stem_d, 2 * tip_l)
    stems = s3d.at(stem, on=s3d.ring(4, stem_r, start=45), z=shoulder)
    tip = s3d.cylinder("tip", tip_d, tip_l)
    tips = s3d.at(tip, on=s3d.ring(4, tip_r, start=45), z=length / 2 - tip_l)
    s3d.join(handle, necks, stems, tips)
    envelope = s3d.at(s3d.cylinder("envelope", 2 * finger_r, length), z=-length / 2)
    s3d.intersect(handle, envelope)
    trim = s3d.at(
        s3d.box("flat", shaft_d, shaft_d, tip_l),
        y=(shaft_d + flat) / 2,
        z=web_start - shaft_l + tip_l,
    )
    other = s3d.transform(s3d.copy(trim), mirror="y")
    s3d.cut(handle, trim, other)
    return s3d.transform(handle, rx=-90)


def tapered_finger(radius, start, shoulder, shaft_d):
    a = 30
    inner = shaft_d
    profile = s3d.poly(
        [
            (inner / math.sqrt(2), inner / math.sqrt(2)),
            (radius * math.cos(math.radians(a)), radius / 2),
            s3d.arc(r=radius, start=a, end=90 - a),
        ]
    )
    h = shoulder - start
    return s3d.sweep("finger", profile, [(0, 0, 0), (0, 0, -h)], scale=shaft_d / (2 * radius))


def handle_housing(name, w=37.5, depth=45.67, h=37.5, wall=6.25, back=10, stem_d=15, stem_l=15, bore_d=10, radius=5):
    cup_l = depth - stem_l
    rear = -depth / 2 + stem_l
    body = s3d.extrude(name, s3d.rect(w, h), cup_l)
    s3d.fillet(body, radius, edges="bottom")
    body = s3d.at(body, rx=-90, y=rear)
    stem = s3d.at(s3d.cylinder("stem", stem_d, stem_l), rx=90, y=rear)
    body = s3d.join(body, stem)
    body = square_cavity(body, w - 2 * wall, h - 2 * wall, cup_l - back)
    body = s3d.hole(body, bore_d, on=s3d.bbox(body, "-Y"))
    return body


def square_cavity(ob, w, h, depth):
    return s3d.pocket(ob, s3d.rect(w, h), depth=depth, on=s3d.bbox(ob, "+Y"))
