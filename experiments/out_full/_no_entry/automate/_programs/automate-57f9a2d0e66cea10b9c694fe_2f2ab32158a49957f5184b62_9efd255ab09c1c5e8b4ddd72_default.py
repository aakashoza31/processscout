import math
import sand3d as s3d


def star_wheel_mechanism():
    part_c = part_c_body()
    right_wheel_carrier = wheel(part_c, "right_wheel_carrier")
    center_crank_carrier = crank_arm(part_c, "center_crank_carrier", x=0.01, y=-0.03, z=3.16)
    left_wheel_carrier = wheel(part_c, "left_wheel_carrier", side=-1)
    return s3d.assembly("star_wheel_mechanism", part_c, right_wheel_carrier, center_crank_carrier, left_wheel_carrier)


def wheel(parent, name, side=1):
    frame = s3d.local(parent, 101.61 * side, -0.03, 6.33, 0, 0, 0)
    body = s3d.at(wheel_carrier_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def crank_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(center_crank_carrier_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def part_c_body():
    connecting_link_piece = s3d.transform(connecting_link("part_c_body_connecting_link"), x=0.01, y=-0.03, z=1.57)
    center_pivot_piece = s3d.transform(rod("part_c_body_center_pivot", 19.05, 38.1), x=0.01, y=-0.03, z=22.21)
    axle_pin_1 = s3d.transform(rod("part_c_body_axle_pin_1", 19.05, 50.8), x=101.61, y=-0.03, z=28.56)
    thrust_washer_2 = s3d.transform(thrust_washer("part_c_body_thrust_washer_2"), x=-101.59, y=-0.03, z=4.75)
    axle_pin_2 = s3d.transform(rod("part_c_body_axle_pin_2", 19.05, 50.8), x=-101.59, y=-0.03, z=28.56)
    thrust_washer_3 = s3d.transform(thrust_washer("part_c_body_thrust_washer_3"), x=101.61, y=-0.03, z=4.75)
    return s3d.group(
        "part_c_body",
        connecting_link_piece,
        center_pivot_piece,
        axle_pin_1,
        thrust_washer_2,
        axle_pin_2,
        thrust_washer_3,
    )


def wheel_carrier_body(name):
    star_wheel_piece = s3d.transform(star_wheel(f"{name}_star_wheel"), x=0, y=0, z=1.59)
    thrust_washer_piece = s3d.transform(thrust_washer(f"{name}_thrust_washer"), x=0, y=0, z=4.76)
    return s3d.group(name, star_wheel_piece, thrust_washer_piece)


def center_crank_carrier_body(name):
    crank_plate_piece = s3d.transform(crank_plate(f"{name}_crank_plate"), x=0, y=0, z=1.59)
    crank_pin_piece = s3d.transform(rod(f"{name}_crank_pin", 19.05, 25.4), x=25.54, y=43.91, z=15.88)
    return s3d.group(name, crank_plate_piece, crank_pin_piece)


def star_wheel(
    name,
    outer_d=177.8,
    t=3.175,
    scallop_d=71.12,
    scallop_radius=101.6,
    slot_d=20.32,
    slot_root=29.85,
    bore_d=19.05,
):
    plate = s3d.extrude(name, s3d.circle(outer_d), t, both=True)
    scallops(plate, scallop_d, scallop_radius)
    radial_slots(plate, slot_d, slot_root, outer_d)
    s3d.hole(plate, bore_d)
    return plate


def scallops(plate, diameter, radius):
    s3d.hole(plate, diameter, on=s3d.ring(6, radius))


def radial_slots(plate, diameter, root, extent):
    length = extent - root + diameter
    tool = s3d.extrude("radial_slot", s3d.slot(length, diameter), extent, both=True)
    tool = s3d.at(tool, on=s3d.ring(6, (extent + root) / 2, start=90))
    s3d.cut(plate, tool)


def crank_plate(name, d=127.92, t=3.18, hole_d=19.05, offset_x=25.54, offset_y=43.91):
    plate = s3d.extrude(name, s3d.circle(d), t, both=True)
    s3d.hole(plate, hole_d, on=[(0, 0), (offset_x, offset_y)])
    return plate


def connecting_link(name, length=261.14, width=141.41, thickness=3.175, hole_d=19.05):
    half_x = length / 2
    half_y = width / 2
    end_x = 101.6
    corner = 34
    tip_extra = 14.25
    outline = s3d.poly(
        [
            (-half_x - corner - tip_extra, 0),
            (0, half_y + 3),
            (half_x + corner + tip_extra, 0),
            (0, -half_y - 3),
        ],
        fillet=corner,
    )
    plate = s3d.extrude(name, outline, thickness, both=True)
    s3d.hole(plate, hole_d, on=s3d.grid(3, 1, end_x))
    return plate


def rod(name, d, length):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True))


def thrust_washer(name):
    ob = s3d.extrude(name, s3d.circle(25.4), 3.18, both=True)
    s3d.hole(ob, 19.1)
    return s3d.at(ob)
