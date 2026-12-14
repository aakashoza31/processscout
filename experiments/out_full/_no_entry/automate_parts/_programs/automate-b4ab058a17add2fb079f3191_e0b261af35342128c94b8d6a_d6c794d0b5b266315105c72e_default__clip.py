import math

import sand3d as s3d


def clip_alone():
    b0 = clip_body()
    return s3d.assembly("clip_alone", b0)


def clip_body():
    return s3d.group(
        "clip_body",
        s3d.transform(clip("clip"), x=0, y=0, z=20.77, rx=0, ry=0, rz=0),
    )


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
    s3d.pocket(
        body,
        s3d.rect(neck, upper_z - lower_z),
        on=s3d.Frame((0, (upper_z + lower_z) / 2, depth / 2)),
    )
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
