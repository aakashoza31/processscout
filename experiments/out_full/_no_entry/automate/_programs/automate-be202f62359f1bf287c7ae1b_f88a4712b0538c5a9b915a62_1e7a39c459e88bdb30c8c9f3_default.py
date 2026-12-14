import sand3d as s3d


def helical_impeller():
    rotor = rotor_body()
    sliding_collar = collar(rotor, "sliding_collar", x=12.42, y=3.34, z=125.51)
    return s3d.assembly("helical_impeller", rotor, sliding_collar)


def collar(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_collar = s3d.at(sliding_collar_body(name), on=frame)
    s3d.joint(f"{name}_slide", sliding_collar, frame, kind="prismatic", range=(-125.5, 0.3))
    s3d.joint(f"{name}_spin", sliding_collar, frame, kind="continuous")
    return sliding_collar


def rotor_body():
    impeller_blade_1 = s3d.transform(impeller_blade("impeller_blade_1"), x=0.78, y=-30.1, z=64.67, rz=60)
    impeller_blade_2 = s3d.transform(impeller_blade("impeller_blade_2"), x=-10.72, y=30.15, z=64.67, rz=-60)
    impeller_blade_3 = s3d.transform(impeller_blade("impeller_blade_3"), x=47.21, y=9.98, z=64.67, rz=180)
    return s3d.group("rotor", impeller_blade_1, impeller_blade_2, impeller_blade_3)


def sliding_collar_body(name):
    sliding_collar_piece = s3d.transform(shaft_collar(f"{name}_piece"), z=1.75)
    return s3d.group(name, sliding_collar_piece)


def impeller_blade(
    name, width=95.69, depth=151.88, height=129.29, shaft_d=12.7, shaft_len=118.11, foot_t=2.28, chord=50.8
):
    sx = 34.79
    sy = 6.64
    bottom = -height / 2
    foot_w = 47.75
    foot_depth = depth / 2 + sy
    foot = s3d.at(s3d.extrude(name, s3d.rect(foot_w, foot_depth), foot_t), x=sx, y=sy - foot_depth / 2, z=bottom)
    shaft_top = bottom + foot_t + shaft_len
    shaft = s3d.at(s3d.cylinder("shaft", shaft_d, shaft_len), x=sx, y=sy, z=bottom + foot_t)
    cap_h = 5.08
    cap = s3d.at(s3d.cylinder("cap", 11.53, cap_h), x=sx, y=sy, z=shaft_top)
    nib = s3d.at(
        s3d.extrude("drive", s3d.polygon(3, shaft_d / 2), height / 2 - shaft_top - cap_h),
        x=sx,
        y=sy,
        z=shaft_top + cap_h,
    )
    vane = blade_vane(chord, bottom + foot_t, 39.24, depth, width)
    return s3d.join(foot, shaft, cap, nib, vane)


def blade_vane(chord, bottom, top, depth, width):
    thickness = chord / 8
    profile = s3d.spline(
        [
            (-0.5 * chord, 0),
            (-0.46 * chord, -thickness * 0.8),
            (-0.35 * chord, -thickness),
            (0, -thickness * 0.5),
            (0.5 * chord, 0.05 * chord),
            (0, thickness * 0.5),
            (-0.35 * chord, thickness),
        ],
        closed=True,
    )
    span = top - bottom
    mid_x = -(width - chord) / 4
    return s3d.loft(
        "vane",
        s3d.at(profile, x=25, y=-50, z=bottom, rz=117),
        s3d.at(profile, x=17, y=-37, z=bottom + span / 6, rz=70),
        s3d.at(profile, x=mid_x, y=-11, z=bottom + span / 2, rz=30),
        s3d.at(profile, x=mid_x + 1, y=16, z=bottom + span * 0.7, rz=10),
        s3d.at(profile, x=14, y=depth / 2 - thickness, z=top, rz=0),
    )


def shaft_collar(name):
    ob = s3d.extrude(name, s3d.circle(22.02), 3.51, both=True)
    s3d.hole(ob, 7.98)
    return s3d.at(ob)
