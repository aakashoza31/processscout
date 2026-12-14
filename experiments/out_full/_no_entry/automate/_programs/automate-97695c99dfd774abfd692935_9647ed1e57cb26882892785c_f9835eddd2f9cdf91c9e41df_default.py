import sand3d as s3d


def pinwheel():
    fixed_vanes = fixed_vanes_body()
    rotating_vane = vane(fixed_vanes, "rotating_vane", x=47.65, y=-56.79, z=-0.03, rz=54)
    return s3d.assembly("pinwheel", fixed_vanes, rotating_vane)


def vane(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_vane = s3d.at(rotating_vane_body(name), on=frame)
    s3d.joint(f"{name}_spin", rotating_vane, frame, kind="continuous")
    return rotating_vane


def fixed_vanes_body():
    pinwheel_vane_1 = s3d.transform(pinwheel_vane("pinwheel_vane_1"), x=47.65, y=26.91, z=0.2)
    pinwheel_vane_3 = s3d.transform(pinwheel_vane("pinwheel_vane_3"), x=47.65, y=26.91, z=0.2)
    return s3d.group("fixed_vanes", pinwheel_vane_1, pinwheel_vane_3)


def rotating_vane_body(name):
    piece = s3d.transform(pinwheel_vane(f"{name}_piece"), y=83.7, z=0.23)
    return s3d.group(name, piece)


def pinwheel_vane(name, w=111.59, d=125.24, t=0.46):
    x = w * 0.48
    hub = s3d.extrude(
        "hub",
        s3d.spline(
            [
                (-x, d * 0.24),
                (-x * 0.78, d * 0.31),
                (-x * 0.30, d * 0.32),
                (x * 0.30, d * 0.32),
                (x, d * 0.24),
                (x * 0.91, d * 0.02),
                (x * 0.58, -d * 0.15),
                (x * 0.36, -d * 0.39),
                (0, -d * 0.50),
                (-x * 0.36, -d * 0.39),
                (-x * 0.58, -d * 0.15),
                (-x * 0.91, d * 0.02),
            ],
            closed=True,
        ),
        t,
        both=True,
    )
    top = s3d.extrude(
        "top_tab",
        s3d.poly([(-w * 0.12, d * 0.32), (0, d * 0.50), (w * 0.12, d * 0.32)]),
        t,
        both=True,
    )
    left = s3d.extrude(
        "left_tab",
        s3d.poly([(-w * 0.37, -d * 0.08), (-w * 0.50, -d * 0.25), (-w * 0.25, -d * 0.25)]),
        t,
        both=True,
    )
    right = s3d.transform(s3d.copy(left), mirror="x")
    s3d.join(hub, top, left, right)
    s3d.hole(hub, 16, on=[(0, d * 0.24), (-w * 0.19, -d * 0.11), (w * 0.19, -d * 0.11)])
    return hub
