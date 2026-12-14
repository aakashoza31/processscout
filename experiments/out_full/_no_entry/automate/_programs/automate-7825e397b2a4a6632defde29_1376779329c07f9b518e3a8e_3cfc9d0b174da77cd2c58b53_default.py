import math
import sand3d as s3d


def handwheel_assembly():
    fixed_mount = fixed_mount_body()
    handwheel_rotor = handwheel(fixed_mount, "handwheel_rotor", x=27.68, y=-0.05, z=22.02)
    cover_rotor = cover(handwheel_rotor, "cover_rotor", z=-3)
    return s3d.assembly("handwheel_assembly", fixed_mount, handwheel_rotor, cover_rotor)


def handwheel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    handwheel_rotor = s3d.at(handwheel_rotor_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", handwheel_rotor, frame, kind="continuous")
    return handwheel_rotor


def cover(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    cover_rotor = s3d.at(cover_rotor_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", cover_rotor, frame, kind="continuous")
    return cover_rotor


def fixed_mount_body():
    piece = s3d.transform(wheel_mount("fixed_mount_piece"), x=-0.62, y=-0.05, z=5.02)
    return s3d.group("fixed_mount", piece)


def handwheel_rotor_body(name):
    piece = s3d.transform(spoked_handwheel(f"{name}_piece"), z=-6)
    return s3d.group(name, piece)


def cover_rotor_body(name):
    piece = s3d.transform(cover_disc(f"{name}_piece"), z=1.5)
    return s3d.group(name, piece)


def wheel_mount(
    name,
    width=176.6,
    depth=120,
    thickness=10,
    center=28.3,
    opening=100,
    hub_d=30,
    spoke_width=10,
    corner_d=40,
    bore_d=10,
    counterbore_d=22.25,
    counterbore_depth=7.25,
):
    r = depth / 2
    cx = center - r * 2 / math.sqrt(3)
    cy = -corner_d
    start = 210
    end = 310
    outline = s3d.poly(
        [
            (center + r * math.cos(math.radians(120)), r * math.sin(math.radians(120))),
            (-width / 2, r / math.sqrt(3) - (width / 2 + center) / math.sqrt(3) + r / math.sqrt(3)),
            (cx + corner_d / 2 * math.cos(math.radians(start)), cy + corner_d / 2 * math.sin(math.radians(start))),
            s3d.arc(center=(cx, cy), r=corner_d / 2, start=start, end=end),
            (center + r * math.cos(math.radians(230)), r * math.sin(math.radians(230))),
            s3d.arc(center=(center, 0), r=r, start=230, end=480),
        ]
    )
    plate = s3d.extrude(name, outline, thickness, both=True)
    s3d.hole(plate, opening, on=(center, 0))
    add_spokes(plate, center, opening / 2, hub_d, spoke_width, thickness)
    s3d.hole(plate, bore_d, on=s3d.Frame((center, 0, thickness / 2)), cbore=(counterbore_d, counterbore_depth))
    return plate


def add_spokes(plate, center, radius, hub_d, width, thickness):
    hub = s3d.at(s3d.extrude("hub", s3d.circle(hub_d), thickness, both=True), x=center)
    spoke = s3d.at(s3d.extrude("spoke", s3d.rect(radius, width), thickness, both=True), x=radius / 2)
    copies = s3d.at(spoke, on=s3d.ring(3, 0, on=s3d.Frame((center, 0, 0))))
    s3d.join(plate, hub, copies)


def cover_disc(name):
    return s3d.at(s3d.extrude(name, s3d.circle(120.0), 3.0, both=True))


def spoked_handwheel(
    name,
    outer_d=122.5,
    thickness=12,
    rim_inner_d=100,
    hub_d=20,
    bore_d=8,
    plate_t=9,
    spoke_w=10,
    spoke_angle=78,
    socket_d=12,
):
    wheel = s3d.extrude(name, s3d.circle(outer_d), plate_t)
    wheel = s3d.at(wheel, z=-thickness / 2)
    wheel = s3d.hole(wheel, rim_inner_d)
    hub = s3d.at(s3d.extrude("hub", s3d.circle(hub_d), plate_t), z=-thickness / 2)
    wheel = s3d.join(wheel, hub, make_spokes(rim_inner_d / 2, spoke_w, plate_t, -thickness / 2, spoke_angle))
    wheel = s3d.hole(wheel, bore_d)
    wheel = s3d.pocket(
        wheel,
        s3d.polygon(6, socket_d),
        depth=plate_t - (thickness - plate_t),
        on=s3d.Frame((0, 0, plate_t - thickness / 2)),
    )
    return wheel


def make_spokes(radius, width, height, base, angle):
    tool = s3d.at(s3d.extrude("spoke", s3d.rect(radius, width), height), x=radius / 2, z=base)
    return s3d.at(tool, on=s3d.ring(3, 0, start=angle))
