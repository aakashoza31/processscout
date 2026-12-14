import math
import sand3d as s3d


def taper_bushing_fixture():
    part_c = part_c_body()
    front_rotor = rotor(part_c, "front_rotor", x=41.41, y=-77.19, z=2.62)
    left_rotor = rotor(part_c, "left_rotor", x=-124.42, y=0.04, z=2.62)
    right_rotor = rotor(part_c, "right_rotor", x=133.66, y=-77.12, z=2.62)
    return s3d.assembly("taper_bushing_fixture", part_c, front_rotor, left_rotor, right_rotor)


def rotor(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    role = s3d.at(rotor_body(name), on=frame)
    s3d.joint(f"{name}_spin", role, frame, kind="continuous")
    return role


def part_c_body():
    bushing_1 = s3d.transform(bushing("bushing_1"), x=41.41, y=-77.19, z=85.52, rx=0, ry=0, rz=0)
    bushing_2 = s3d.transform(bushing("bushing_2"), x=133.66, y=-77.12, z=85.52, rx=0, ry=0, rz=0)
    plate_piece = s3d.transform(mounting_plate("mounting_plate"), x=0.01, y=0.04, z=16.52, rx=0, ry=0, rz=0)
    bushing_3 = s3d.transform(bushing("bushing_3"), x=-124.42, y=0.04, z=85.52, rx=0, ry=0, rz=0)
    return s3d.group("part_c_body", bushing_1, bushing_2, plate_piece, bushing_3)


def rotor_body(name):
    piece = s3d.transform(tapered_plug(f"{name}_piece"), x=0, y=0, z=67.7, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def bushing(name, height=105, bottom_d=55, top_d=73, bore_bottom=52.86, bore_top=70.4, base=5):
    z0 = -height / 2
    z1 = height / 2
    profile = [
        (0, z0),
        (bottom_d / 2, z0),
        (top_d / 2, z1),
        (bore_top / 2, z1),
        (bore_bottom / 2, z0 + base),
        (0, z0 + base),
    ]
    return s3d.revolve(name, profile)


def tapered_plug(name, height=64.6, large_d=64.19, half_angle=5.01):
    small_d = large_d - 2 * height * math.tan(math.radians(half_angle))
    plug = s3d.extrude(name, s3d.circle(small_d), height, taper=-half_angle, both=True)
    return plug


def mounting_plate(name):
    return s3d.extrude(name, s3d.rect(677.17, 501.42), 33.0, both=True)
