import math

import sand3d as s3d


def flanged_post_alone():
    b0 = flanged_post_body()
    return s3d.assembly("flanged_post_alone", b0)


def flanged_post_body():
    return s3d.group(
        "flanged_post_body",
        s3d.transform(flanged_post("flanged_post"), x=0, y=0, z=711.2, rx=0, ry=0, rz=0),
    )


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
        [
            (0, z),
            (radius + r, z),
            s3d.arc(center=(radius + r, z + r), r=r, start=270, end=180),
            (0, z + r),
        ]
    )
    return s3d.revolve("root_blend", profile)


def blind_bore(part, d, bottom, depth):
    return s3d.hole(part, d, depth=depth, on=s3d.Frame((0, 0, bottom), normal=(0, 0, -1)))
