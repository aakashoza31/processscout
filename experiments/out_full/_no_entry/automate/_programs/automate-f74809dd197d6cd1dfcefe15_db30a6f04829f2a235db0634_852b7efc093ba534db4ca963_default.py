import sand3d as s3d


def folding_sawhorse():
    fixed_leg_set = fixed_leg_set_body()
    folding_leg_set = folding_leg_assembly(fixed_leg_set, "folding_leg_set", x=-286.95, z=801.62, rx=90, ry=30, rz=-90)
    return s3d.assembly("folding_sawhorse", fixed_leg_set, folding_leg_set)


def folding_leg_assembly(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    folding_leg_set = s3d.at(folding_leg_set_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", folding_leg_set, frame, kind="continuous")
    return folding_leg_set


def fixed_leg_set_body():
    support_leg_1 = s3d.transform(support_leg("support_leg_1"), x=-306, y=-137.5, z=563.47, rx=-30)
    outer_stretcher_1 = s3d.transform(
        block("outer_stretcher_1", 19.05, 88.9, 650), x=-0.05, y=-93.97, z=746.81, rx=90, ry=30, rz=90
    )
    outer_stretcher_2 = s3d.transform(
        block("outer_stretcher_2", 19.05, 88.9, 650), x=-0.05, y=-461.82, z=109.68, rx=90, ry=30, rz=90
    )
    support_leg_4 = s3d.transform(support_leg("support_leg_4"), x=305.9, y=-137.5, z=563.47, rx=-30)
    return s3d.group("fixed_leg_set", support_leg_1, outer_stretcher_1, outer_stretcher_2, support_leg_4)


def folding_leg_set_body(name):
    support_leg_1 = s3d.transform(support_leg(f"{name}_support_leg_1"), y=-275, z=-554.75, ry=90, rz=90)
    support_leg_2 = s3d.transform(support_leg(f"{name}_support_leg_2"), y=-275, z=-19.05, ry=90, rz=90)
    inner_stretcher_1 = s3d.transform(
        block(f"{name}_inner_stretcher_1", 19.05, 88.9, 573.8), x=-53.98, y=-94.45, z=-286.9
    )
    inner_stretcher_2 = s3d.transform(
        block(f"{name}_inner_stretcher_2", 19.05, 88.9, 573.8), x=-53.98, y=-830.15, z=-286.9
    )
    return s3d.group(name, support_leg_1, support_leg_2, inner_stretcher_1, inner_stretcher_2)


def support_leg(name, w=38.1, d=88.9, h=1250):
    leg = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    bore(leg, w, d, h)
    return leg


def bore(leg, w, d, h):
    s3d.hole(leg, 10, on=s3d.local(leg, z=h * 0 + 275, ry=90))


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)
