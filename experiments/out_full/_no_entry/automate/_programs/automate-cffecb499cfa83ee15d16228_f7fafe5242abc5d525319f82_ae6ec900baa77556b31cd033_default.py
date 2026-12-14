import sand3d as s3d


def part_a_assembly():
    fixed_mount = fixed_mount_body()
    part_b_body = forked_mount(fixed_mount, "part_b_body", x=43.2, y=-0.02, z=25.41)
    return s3d.assembly("part_a_assembly", fixed_mount, part_b_body)


def forked_mount(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_b_body = s3d.at(part_b_body_builder(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", part_b_body, frame, kind="continuous")
    return part_b_body


def fixed_mount_body():
    part = collared_mount_plate("fixed_mount_piece")
    part = s3d.transform(part, x=0.02, y=-0.02, z=38.11)
    return s3d.group("fixed_mount", part)


def part_b_body_builder(name):
    part = forked_mount_plate(f"{name}_piece")
    part = s3d.transform(part, x=-43.18, y=0, z=-12.7)
    return s3d.group(name, part)


def collared_mount_plate(
    name,
    w=99.06,
    d=132.08,
    h=25.4,
    t=5.08,
    pitch=59.69,
    ear_d=12.7,
    hole_d=4.32,
    collar_d=73.66,
    bore_d=66.04,
    collar_y=-24.13,
    notch_y=33.02,
):
    side = (w - ear_d) / 2
    notch_x = -collar_y
    lip_x = side - ear_d / 2
    outline = s3d.poly(
        [
            (-side, -d / 2),
            (side, -d / 2),
            (side, d / 2),
            (lip_x, d / 2),
            (notch_x, notch_y),
            (-notch_x, notch_y),
            (-lip_x, d / 2),
            (-side, d / 2),
        ]
    )
    plate = s3d.at(s3d.extrude(name, outline, t), z=-h / 2)
    plate = mounting_ears(plate, side, pitch, ear_d, hole_d, t, -h / 2)
    collar = s3d.at(s3d.cylinder("collar", collar_d, h - t), y=collar_y, z=-h / 2 + t)
    plate = s3d.join(plate, collar)
    s3d.hole(plate, bore_d, on=s3d.Frame((0, collar_y, h / 2)))
    return plate


def mounting_ears(plate, side, pitch, diameter, bore, thickness, bottom):
    frames = s3d.grid(2, 3, 2 * side, pitch)
    ears = s3d.at(s3d.cylinder("ear", diameter, thickness), on=frames, z=bottom)
    plate = s3d.join(plate, ears)
    return s3d.hole(plate, bore, on=frames)


def forked_mount_plate(name, w=99.06, d=132.08, t=5.08, bore_d=66.04, hole_d=4.32, pitch=59.69):
    x = w / 2 - 6.35
    y = d / 2
    ear_d = 12.7
    shoulder = 18.0
    notch_y = 33.02
    outline = s3d.poly(
        [(-x, -y), (x, -y), (x, y - 6.35), (x - shoulder, notch_y), (-x + shoulder, notch_y), (-x, y - 6.35)]
    )
    plate = s3d.at(s3d.extrude(name, outline, t), z=7.62)
    ears = s3d.at(s3d.cylinder("ear", ear_d, t), z=7.62)
    frames = s3d.grid(2, 3, 2 * x, pitch)
    ears = s3d.at(ears, on=frames)
    s3d.join(plate, ears)
    hub = s3d.at(s3d.cylinder("hub", 73.66, 20.32), z=-12.7, y=-24.13)
    s3d.join(plate, hub)
    s3d.hole(plate, bore_d, on=(0, -24.13))
    s3d.hole(plate, hole_d, on=frames)
    return plate
