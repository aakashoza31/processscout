import sand3d as s3d
import math


def part_a_assembly():
    cap_support = cap_support_body()
    part_b_body = spinning_body(cap_support, "part_b_body", x=0.02, y=-0.03, z=1422.39)
    return s3d.assembly("part_a_assembly", cap_support, part_b_body)


def spinning_body(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_b_body = s3d.at(part_b_body_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", part_b_body, frame, kind="continuous")
    return part_b_body


def cap_support_body():
    cap_support_piece = post_cap("cap_support_piece")
    cap_support_piece = s3d.transform(cap_support_piece, x=0.02, y=-0.03, z=1435.09)
    return s3d.group("cap_support", cap_support_piece)


def part_b_body_body(name):
    part_b_body_piece = flanged_post(f"{name}_piece")
    part_b_body_piece = s3d.transform(part_b_body_piece, z=-711.2)
    return s3d.group(name, part_b_body_piece)


def post_cap(name):
    return s3d.at(s3d.extrude(name, s3d.circle(76.2), 25.4, both=True))


def flanged_post(
    name,
    w=304.8,
    d=635,
    h=1422.4,
    bore_d=127,
    shaft_d=228.6,
    flange_t=25.4,
    root_r=101.6,
    corner_r=50.8,
    bore_depth=1016,
):
    bottom = -h / 2
    shoulder = h / 2 - bore_d - (shaft_d - bore_d) / 2
    outline = flange_outline(w, d, corner_r)
    plate = s3d.at(s3d.extrude(name, outline, flange_t), z=bottom)
    stem = s3d.at(s3d.cylinder("stem", shaft_d, shoulder - bottom - flange_t), z=bottom + flange_t)
    taper = s3d.at(s3d.cone("shoulder", shaft_d, (shaft_d - bore_d) / 2, d2=bore_d), z=shoulder)
    tip = s3d.at(s3d.cylinder("tip", bore_d, bore_d), z=h / 2 - bore_d)
    blend = root_blend(shaft_d / 2, root_r, bottom + flange_t)
    limit = s3d.at(s3d.extrude("limit", outline, root_r), z=bottom + flange_t)
    blend = s3d.intersect(blend, limit)
    part = s3d.join(plate, stem, taper, tip, blend)
    return blind_bore(part, bore_d, bottom, bore_depth)


def flange_outline(w, d, r):
    return s3d.poly(
        [
            (0, -d / 2),
            (w / 2, -d / 2 + w / 2),
            (w / 2, d / 2 - w / 2),
            (0, d / 2),
            (-w / 2, d / 2 - w / 2),
            (-w / 2, -d / 2 + w / 2),
        ],
        fillet=r,
    )


def root_blend(radius, r, z):
    profile = s3d.poly(
        [(0, z), (radius + r, z), s3d.arc(center=(radius + r, z + r), r=r, start=270, end=180), (0, z + r)]
    )
    return s3d.revolve("root_blend", profile)


def blind_bore(part, d, bottom, depth):
    return s3d.hole(part, d, depth=depth, on=s3d.Frame((0, 0, bottom), normal=(0, 0, -1)))
