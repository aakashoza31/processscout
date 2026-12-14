import math
import sand3d as s3d


def sliding_gate_latch():
    clip = clip_body()
    bolt_carriage = carriage(clip, "bolt_carriage", z=46.04)
    return s3d.assembly("sliding_gate_latch", clip, bolt_carriage, bolt_carriage=bolt_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    bolt_carriage = s3d.at(bolt_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", bolt_carriage, frame, kind="prismatic", range=(-13.9, 9.3))
    return bolt_carriage


def clip_body():
    clip_piece = s3d.transform(clip("clip_piece"), z=20.75)
    return s3d.group("clip_body", clip_piece)


def bolt_carriage_body(name):
    bolt_carriage_piece = sliding_bolt(f"{name}_piece")
    bolt_carriage_piece = s3d.transform(bolt_carriage_piece, x=0, y=-1.5, z=-23.02, rx=180, ry=0, rz=180)
    return s3d.group(name, bolt_carriage_piece)


def clip(
    name,
    width=16.25,
    depth=6,
    height=41.5,
    stem_width=8.4,
    lower_z=3.57,
    upper_z=13.95,
    lower_bore=12.85,
    upper_bore=10.2,
    crown_d=13.6,
    key_d=2,
    ring_depth=5,
    blend_z=-3.5,
):
    r = width / 2
    crown = crown_d / 2
    foot = -height / 2
    shoulder_z = -5.79
    shoulder_r = 5
    shoulder_x = stem_width / 2 + shoulder_r
    a = math.degrees(math.atan2(lower_z - shoulder_z, -shoulder_x))
    tangent = math.degrees(math.asin((r - crown) / (upper_z - lower_z)))
    tx = crown * math.cos(math.radians(tangent))
    tz = upper_z + crown * math.sin(math.radians(tangent))
    profile = s3d.poly(
        [
            (stem_width / 2, foot),
            (stem_width / 2, shoulder_z),
            s3d.arc(center=(shoulder_x, shoulder_z), r=shoulder_r, start=180, end=a),
            s3d.arc(center=(0, lower_z), r=r, start=a - 180, end=tangent),
            (tx, tz),
            s3d.arc(center=(0, upper_z), r=crown, start=tangent, end=180 - tangent),
            (-r * math.cos(math.radians(tangent)), lower_z + r * math.sin(math.radians(tangent))),
            s3d.arc(center=(0, lower_z), r=r, start=180 - tangent, end=360 - a),
            s3d.arc(center=(-shoulder_x, shoulder_z), r=shoulder_r, start=180 - a, end=0),
            (-stem_width / 2, foot),
        ]
    )
    body = s3d.extrude(name, profile, depth, both=True)
    body = aperture(body, lower_bore, upper_bore, lower_z, upper_z, stem_width, depth)
    body = s3d.at(body, rx=90)
    body = depth_blend(body, width, depth, ring_depth, foot, height / 2, blend_z, shoulder_r)
    return stem_keyway(body, key_d, foot, lower_z, depth)


def aperture(body, lower_d, upper_d, lower_z, upper_z, neck, depth):
    s3d.hole(body, lower_d, on=(0, lower_z))
    s3d.hole(body, upper_d, on=(0, upper_z))
    s3d.pocket(body, s3d.rect(neck, upper_z - lower_z), on=s3d.Frame((0, (upper_z + lower_z) / 2, depth / 2)))
    return body


def depth_blend(body, width, depth, ring_depth, foot, top, z, r):
    c = r - depth / 2
    angle = math.degrees(math.acos((ring_depth / 2 + c) / r))
    end_z = z + r * math.sin(math.radians(angle))
    p = s3d.poly(
        [
            (-depth / 2, foot),
            (depth / 2, foot),
            (depth / 2, z),
            s3d.arc(center=(-c, z), r=r, start=0, end=angle),
            (ring_depth / 2, top),
            (-ring_depth / 2, top),
            (-ring_depth / 2, end_z),
            s3d.arc(center=(c, z), r=r, start=180 - angle, end=180),
        ]
    )
    tool = s3d.extrude("depth envelope", p, width * 2, both=True)
    tool = s3d.at(tool, rx=90, rz=90)
    return s3d.intersect(body, tool)


def stem_keyway(body, d, foot, top, depth):
    s3d.hole(body, d, on=s3d.Frame((0, 0, top)), depth=top - foot)
    tool = s3d.at(s3d.box("key opening", d, depth / 2, top - foot), y=-depth / 4, z=foot)
    return s3d.cut(body, tool)


def sliding_bolt(
    name, w=4.553, d=3, length=18.32, bore_d=2, cross_d=12.85, cross_z=-15.17, side_x=0.97, side_y=0.26, side_z=0.04
):
    bolt = s3d.extrude(name, s3d.rect(w, d), length, both=True)
    intercept = w / 2 - side_y / side_x * d / 2 - side_z / side_x * length / 2
    bolt = trim_sides(bolt, intercept, side_x, side_y, side_z)
    bolt = s3d.hole(bolt, bore_d, on=s3d.Frame((0, d / 2, length / 2)), depth=length)
    return s3d.hole(bolt, cross_d, on=s3d.Frame((0, d / 2, cross_z), normal=(0, 1, 0)), depth=d)


def trim_sides(ob, intercept, nx, ny, nz):
    ob = s3d.split(ob, s3d.Frame((intercept, 0, 0), normal=(-nx, ny, -nz)), keep="above")
    return s3d.split(ob, s3d.Frame((-intercept, 0, 0), normal=(nx, ny, -nz)), keep="above")
