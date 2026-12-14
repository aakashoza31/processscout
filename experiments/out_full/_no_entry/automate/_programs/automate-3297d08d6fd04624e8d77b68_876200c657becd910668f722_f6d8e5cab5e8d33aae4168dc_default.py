import sand3d as s3d


def telescoping_pole():
    inner_stage = inner_stage_body()
    outer_stage = stage(inner_stage, "outer_stage", z=812.8, rx=180)
    middle_stage = sliding_stage(outer_stage, "middle_stage", z=406.4)
    return s3d.assembly("telescoping_pole", inner_stage, outer_stage, middle_stage)


def stage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    outer_stage = s3d.at(outer_stage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", outer_stage, frame, kind="prismatic", range=(-430.9, 0))
    return outer_stage


def sliding_stage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    middle_stage = s3d.at(middle_stage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", middle_stage, frame, kind="prismatic", range=(-406.4, 0))
    return middle_stage


def inner_stage_body():
    end_cap_piece = s3d.transform(end_cap("inner_stage_end_cap"), z=1228.35)
    inner_tube_piece = s3d.transform(tube("inner_stage_inner_tube", d=25.4, length=406.4, bore=12.7), z=1016)
    return s3d.group("inner_stage", end_cap_piece, inner_tube_piece)


def outer_stage_body(name):
    outer_stage_piece = s3d.transform(tube(f"{name}_piece", d=29.21, length=406.4, bore=22.86), z=203.2)
    return s3d.group(name, outer_stage_piece)


def middle_stage_body(name):
    middle_stage_piece = s3d.transform(tube(f"{name}_piece", d=31.75, length=406.4, bore=25.4), z=203.2)
    return s3d.group(name, middle_stage_piece)


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob)


def end_cap(name, d=81.55, h=30.78, bore_d=25.4, bore_depth=6.24, rim_r=3.86, base_d=71.1, dish_z=5.38):
    r = d / 2
    bottom = -h / 2
    rim_z = h / 2 - rim_r
    ring_r = r - rim_r
    profile = s3d.poly(
        [
            (0, bottom),
            (base_d / 2, bottom),
            s3d.spline(
                [
                    (base_d / 2, bottom),
                    (base_d / 2 + 0.5, -h / 4),
                    (r - rim_r / 2, h / 4),
                    (r, rim_z),
                ],
                tangents=((0, 1), (0, 1)),
            ),
            s3d.arc(center=(ring_r, rim_z), r=rim_r, start=0, end=120),
            s3d.spline(
                [
                    (ring_r - rim_r / 2, rim_z + rim_r * 0.866),
                    (r / 2, dish_z + rim_r / 2),
                    (0, dish_z),
                ],
                tangents=((-1, -0.5), (-1, 0)),
            ),
            (0, bottom),
        ]
    )
    cap = s3d.revolve(name, profile)
    return bore(cap, bore_d, bore_depth)


def bore(ob, d, depth):
    return s3d.hole(ob, d, depth=depth, on=s3d.bbox(ob, "-Z"))
