import math
import sand3d as s3d


def adjustable_stand():
    part_a = part_a_body()
    support_post = post(part_a, "support_post", x=-0.02, y=56.62, z=11.44)
    part_b_body = head(support_post, "part_b_body", z=515)
    return s3d.assembly("adjustable_stand", part_a, support_post, part_b_body)


def post(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    support_post = s3d.at(support_post_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", support_post, frame, kind="prismatic", range=(-11.4, 0))
    s3d.joint(f"{name}_spin", support_post, frame, kind="continuous")
    return support_post


def head(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_b_body = s3d.at(part_b_body_fn(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", part_b_body, frame, kind="prismatic", range=(-485, 0))
    s3d.joint(f"{name}_spin", part_b_body, frame, kind="continuous")
    return part_b_body


def part_a_body():
    piece = part_a("part_a")
    piece = s3d.transform(piece, x=-0.01, y=-0.01, z=42.54, rx=-2.63)
    return s3d.group("part_a_body", piece)


def support_post_body(name):
    piece = s3d.transform(support_rod(f"{name}_piece"), z=257.5)
    return s3d.group(name, piece)


def part_b_body_fn(name):
    piece = s3d.transform(part_b(f"{name}_piece"), z=-15)
    return s3d.group(name, piece)


def part_a(name, w=133.51, d=179.31, h=76.86, bore_d=40.4, bore_l=65.85, rim_d=45.5, bore_y=56.47, tilt=2.65, foot=8):
    body = s3d.loft(
        name,
        s3d.station(-h / 2, w, d),
        s3d.station(-h / 2 + foot, w, d),
        s3d.station(-h / 4, w * 0.91, d * 0.90, y=foot),
        s3d.station(0, w * 0.72, d * 0.69, y=bore_y * 0.43),
        s3d.station(h / 4, w * 0.51, d * 0.47, y=bore_y * 0.74),
        s3d.station(h / 2, rim_d, rim_d, y=bore_y - h / 2 * math.sin(math.radians(tilt))),
    )
    return bore(body, bore_d, bore_l, bore_y, tilt, h)


def bore(body, diameter, length, y, tilt, height):
    frame = s3d.Frame(
        (0, y - height / 2 * math.sin(math.radians(tilt)), height / 2),
        normal=(0, -math.sin(math.radians(tilt)), math.cos(math.radians(tilt))),
    )
    return s3d.hole(body, diameter, depth=length, on=frame)


def part_b(
    name,
    w=95,
    d=49.91,
    t=30,
    bore_d=40.5,
    hole_d=5.4,
    arc_d=150.02,
    hole_pitch=60,
    hole_depth=20,
    end_r=5,
    end_z=7.43,
    slope=0.7848,
):
    body = lens_blank(name, w, d, t, arc_d)
    body = underside(body, w, d, t, end_r, end_z, slope)
    s3d.hole(body, bore_d)
    s3d.hole(body, hole_d, on=s3d.grid(2, 1, hole_pitch, on=body.face("top")), depth=hole_depth)
    return body


def lens_blank(name, w, d, t, arc_d):
    shift = (arc_d - d) / 2
    body = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    circle_tool = s3d.at(s3d.extrude("arc", s3d.circle(arc_d), t, both=True), y=shift)
    s3d.intersect(body, circle_tool)
    circle_tool = s3d.at(s3d.extrude("arc", s3d.circle(arc_d), t, both=True), y=-shift)
    return s3d.intersect(body, circle_tool)


def underside(body, w, d, t, r, cz, slope):
    angle = math.degrees(math.atan(1 / slope))
    cx = w / 2 - r
    tx = cx + r * math.cos(math.radians(angle))
    tz = cz - r * math.sin(math.radians(angle))
    foot = tx - (tz + t / 2) / slope
    outline = s3d.poly(
        [
            (-w / 2, t / 2),
            (w / 2, t / 2),
            (w / 2, cz),
            s3d.arc(center=(cx, cz), r=r, start=0, end=-angle),
            (foot, -t / 2),
            (-foot, -t / 2),
            (-tx, tz),
            s3d.arc(center=(-cx, cz), r=r, start=180 + angle, end=180),
        ]
    )
    tool = s3d.at(s3d.extrude("underside", outline, d, both=True), rx=90)
    return s3d.intersect(body, tool)


def support_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(40.0), 515.0, both=True))
