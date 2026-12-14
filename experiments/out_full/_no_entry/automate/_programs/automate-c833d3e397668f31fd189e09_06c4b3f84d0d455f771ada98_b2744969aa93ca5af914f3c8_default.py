import sand3d as s3d
import math


def rotor():
    spindle_support = spindle_support_body()
    upper_blade = blade(spindle_support, "upper_blade", z=35)
    sliding_blade = sliding_spinning_blade(spindle_support, "sliding_blade")
    return s3d.assembly("rotor", spindle_support, upper_blade, sliding_blade)


def blade(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    upper_blade = s3d.at(upper_blade_body(name), on=frame)
    s3d.joint(f"{name}_spin", upper_blade, frame, kind="continuous")
    return upper_blade


def sliding_spinning_blade(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_blade = s3d.at(sliding_blade_body(name), on=frame)
    s3d.joint(f"{name}_slide", sliding_blade, frame, kind="prismatic", range=(-45, 70))
    s3d.joint(f"{name}_spin", sliding_blade, frame, kind="continuous")
    return sliding_blade


def spindle_support_body():
    end_cap_piece = s3d.transform(rod("spindle_support_end_cap", 30, 5), x=1.02, y=0.85, z=122.5, rz=-37.28)
    rotor_hub_piece = s3d.transform(rotor_hub("spindle_support_rotor_hub"), z=57.5)
    spindle_piece = s3d.transform(rod("spindle_support_spindle", 10, 120), z=60)
    return s3d.group("spindle_support", end_cap_piece, rotor_hub_piece, spindle_piece)


def upper_blade_body(name):
    upper_blade_piece = s3d.transform(short_blade(f"{name}_piece"), z=42.5, rz=154.82)
    return s3d.group(name, upper_blade_piece)


def sliding_blade_body(name):
    sliding_blade_piece = s3d.transform(long_blade(f"{name}_piece"), z=50, rz=121.52)
    return s3d.group(name, sliding_blade_piece)


def rod(name, d, length):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True))


def long_blade(name, length=120, width=20, thickness=10, bore_d=10):
    half = length / 2
    outline = s3d.poly(
        [
            (-half, 0),
            (-half * 0.82, -width * 0.16),
            (-half * 0.5, -width * 0.38),
            (0, -width / 2),
            (half * 0.5, -width * 0.38),
            (half * 0.82, -width * 0.16),
            (half, 0),
            (half * 0.82, width * 0.16),
            (half * 0.5, width * 0.38),
            (0, width / 2),
            (-half * 0.5, width * 0.38),
            (-half * 0.82, width * 0.16),
        ]
    )
    blade = s3d.extrude(name, outline, thickness, both=True)
    s3d.hole(blade, bore_d)
    return blade


def rotor_hub(name):
    ob = s3d.extrude(name, s3d.circle(50.0), 5.0, both=True)
    s3d.hole(ob, 10.0)
    return s3d.at(ob)


def short_blade(name, length=80, width=20, thickness=5, bore=10):
    outline = s3d.spline(
        [
            (-length / 2, 0),
            (-length * 0.34, width * 0.28),
            (-length * 0.16, width * 0.43),
            (0, width / 2),
            (length * 0.16, width * 0.43),
            (length * 0.34, width * 0.28),
            (length / 2, 0),
            (length * 0.34, -width * 0.28),
            (length * 0.16, -width * 0.43),
            (0, -width / 2),
            (-length * 0.16, -width * 0.43),
            (-length * 0.34, -width * 0.28),
        ],
        closed=True,
    )
    blade = s3d.extrude(name, outline, thickness, both=True)
    s3d.hole(blade, bore)
    return blade
