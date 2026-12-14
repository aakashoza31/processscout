import sand3d as s3d


def vertical_blind():
    fixed_vanes = fixed_vanes_body()
    adjustable_vane = vane(fixed_vanes, "adjustable_vane", x=-485.07, y=-544.05, z=1082.35, rx=-90)
    return s3d.assembly("vertical_blind", fixed_vanes, adjustable_vane)


def vane(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    adjustable_vane = s3d.at(adjustable_vane_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", adjustable_vane, frame, kind="prismatic", range=(-308.1, 1358.2))
    s3d.joint(f"{name}_spin", adjustable_vane, frame, kind="continuous")
    return adjustable_vane


def fixed_vanes_body():
    blind_vane_1 = s3d.transform(blind_vane("blind_vane_1"), x=-468.12, y=-525, z=569.96)
    blind_vane_2 = s3d.transform(blind_vane("blind_vane_2"), x=-468.12, y=-833.1, z=569.96)
    blind_vane_3 = s3d.transform(blind_vane("blind_vane_3"), x=-468.12, y=-795, z=569.96)
    blind_vane_4 = s3d.transform(blind_vane("blind_vane_4"), x=-468.12, y=-615, z=569.96)
    blind_vane_5 = s3d.transform(blind_vane("blind_vane_5"), x=-468.12, y=-705, z=569.96)
    blind_vane_6 = s3d.transform(blind_vane("blind_vane_6"), x=379.17, y=833.17, z=1372.1)
    blind_vane_7 = s3d.transform(blind_vane("blind_vane_7"), x=-468.12, y=-525, z=569.96)
    blind_vane_8 = s3d.transform(blind_vane("blind_vane_8"), x=-468.12, y=-743.1, z=569.96)
    blind_vane_9 = s3d.transform(blind_vane("blind_vane_9"), x=-468.12, y=-563.1, z=569.96)
    blind_vane_10 = s3d.transform(blind_vane("blind_vane_10"), x=-468.12, y=-653.1, z=569.96)
    blind_vane_12 = s3d.transform(blind_vane("blind_vane_12"), x=-468.12, y=-705, z=569.96)
    blind_vane_13 = s3d.transform(blind_vane("blind_vane_13"), x=-468.12, y=-795, z=569.96)
    blind_vane_14 = s3d.transform(blind_vane("blind_vane_14"), x=-468.12, y=-705, z=569.96)
    blind_vane_15 = s3d.transform(blind_vane("blind_vane_15"), x=-468.12, y=-795, z=569.96)
    blind_vane_16 = s3d.transform(blind_vane("blind_vane_16"), x=-468.12, y=-615, z=569.96)
    blind_vane_17 = s3d.transform(blind_vane("blind_vane_17"), x=-468.12, y=-615, z=569.96)
    blind_vane_18 = s3d.transform(blind_vane("blind_vane_18"), x=468.07, y=833.17, z=1372.1)
    return s3d.group(
        "fixed_vanes",
        blind_vane_1,
        blind_vane_2,
        blind_vane_3,
        blind_vane_4,
        blind_vane_5,
        blind_vane_6,
        blind_vane_7,
        blind_vane_8,
        blind_vane_9,
        blind_vane_10,
        blind_vane_12,
        blind_vane_13,
        blind_vane_14,
        blind_vane_15,
        blind_vane_16,
        blind_vane_17,
        blind_vane_18,
    )


def adjustable_vane_body(name):
    piece = s3d.transform(blind_vane(f"{name}_piece"), x=16.95, y=512.38, z=19.05, rx=90)
    return s3d.group(name, piece)


def blind_vane(name, w=88.9, d=38.1, length=1140, bore_d=10):
    r = 50
    profile = s3d.poly(
        [(-w / 2, -d / 2), (w / 2, -d / 2), s3d.arc(center=(-4.11, -30.95), r=r, start=14, end=90), (-w / 2, d / 2)]
    )
    vane = s3d.extrude(name, profile, length, both=True)
    s3d.hole(vane, bore_d, on=s3d.local(vane, -16.95, 0, length / 2 - 512.38, rx=90), depth=d)
    return vane
