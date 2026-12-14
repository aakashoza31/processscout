import sand3d as s3d
import math


def geneva_drive():
    drive_support = drive_support_body()
    driver_rotor = geneva_driver(drive_support, "driver_rotor", x=63.45, y=-0.01, z=38.06)
    geneva_rotor = spinning_rotor(drive_support, "geneva_rotor", x=-38.15, y=-0.01, z=41.24)
    return s3d.assembly("geneva_drive", drive_support, driver_rotor, geneva_rotor)


def geneva_driver(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    driver_rotor = s3d.at(driver_rotor_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", driver_rotor, frame, kind="continuous")
    return driver_rotor


def spinning_rotor(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    geneva_rotor = s3d.at(geneva_rotor_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", geneva_rotor, frame, kind="continuous")
    return geneva_rotor


def drive_support_body():
    pivot_shaft_1 = s3d.transform(pivot_shaft("pivot_shaft_1"), x=-38.15, y=-0.01, z=22.19)
    pivot_shaft_2 = s3d.transform(pivot_shaft("pivot_shaft_2"), x=63.45, y=-0.01, z=19.01)
    mounting_plate_piece = s3d.transform(mounting_plate("mounting_plate"), x=33.52, y=-0.01, z=1.55)
    return s3d.group("drive_support", pivot_shaft_1, pivot_shaft_2, mounting_plate_piece)


def driver_rotor_body(name):
    driver_rotor_driver_disc = s3d.transform(driver_disc(f"{name}_driver_disc"), z=-1.59, rz=134.31)
    driver_rotor_drive_pin = s3d.transform(rod(f"{name}_drive_pin", d=19.05, length=25.4), x=-49.26, y=-12.41, z=12.7)
    return s3d.group(name, driver_rotor_driver_disc, driver_rotor_drive_pin)


def geneva_rotor_body(name):
    geneva_rotor_piece = s3d.transform(geneva_wheel(f"{name}_piece"), z=1.59, rz=63.02)
    return s3d.group(name, geneva_rotor_piece)


def driver_disc(name, d=127.92, t=3.18, bore_d=19.81, offset_x=25.54, offset_y=43.91):
    disc = s3d.extrude(name, s3d.circle(d), t, both=True)
    s3d.hole(disc, bore_d, on=[(0, 0), (offset_x, offset_y)])
    return disc


def rod(name, d, length):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True))


def pivot_shaft(name, d=19.05, length=38.1):
    return rod(name, d, length)


def geneva_wheel(
    name,
    outer_d=177.8,
    thickness=3.175,
    slot_d=20.32,
    center_d=19.81,
    scallop_d=71.12,
    scallop_radius=101.6,
    root_radius=29.85,
):
    wheel = s3d.extrude(name, s3d.circle(outer_d), thickness, both=True)
    scallops(wheel, scallop_d, scallop_radius)
    radial_slots(wheel, slot_d, root_radius, outer_d)
    s3d.hole(wheel, center_d)
    return wheel


def scallops(wheel, diameter, radius):
    s3d.hole(wheel, diameter, on=s3d.ring(6, radius))


def radial_slots(wheel, diameter, root, reach):
    length = reach
    profile = s3d.slot(length, diameter)
    cutter = s3d.extrude("slot", profile, diameter, both=True)
    cutter = s3d.at(cutter, on=s3d.ring(6, root + (length - diameter) / 2, start=30))
    s3d.cut(wheel, cutter)


def mounting_plate(name, w=201.27, d=141.41, t=3.175, hole_d=19.81, spacing=101.6):
    small_d = 57.94
    mid = -20.87
    left_x = mid - spacing / 2
    right_x = mid + spacing / 2
    outline = s3d.wrap(s3d.at(s3d.circle(small_d), x=left_x), s3d.at(s3d.circle(d), x=right_x))
    plate = s3d.extrude(name, outline, t, both=True)
    s3d.hole(plate, hole_d, on=[(left_x, 0), (right_x, 0)])
    return plate
