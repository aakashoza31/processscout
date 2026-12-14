import math
import sand3d as s3d


def adjustable_mount():
    fixed_plate = fixed_plate_body()
    part_b_body = sliding_spinning_body(fixed_plate, "part_b_body", x=82.52, y=-19.38, z=16, ry=-90)
    return s3d.assembly("adjustable_mount", fixed_plate, part_b_body)


def sliding_spinning_body(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    frame_2 = frame.turn(ry=-90)
    body = s3d.at(part_b_body(name), on=frame_2)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=(-21.6, 21.6))
    s3d.joint(f"{name}_spin", body, frame_2, kind="continuous")
    return body


def fixed_plate_body():
    nameplate_piece = nameplate("nameplate_piece")
    s3d.transform(nameplate_piece, x=-0.03, y=-19.9, z=63.62, rx=-90, ry=0, rz=180)
    return s3d.group("fixed_plate", nameplate_piece)


def part_b_body(name):
    piece = part_b(f"{name}_piece")
    s3d.transform(piece, x=82.55, y=19.99, z=-47.62, rx=180, ry=0, rz=180)
    return s3d.group(name, piece)


def nameplate(name, w=184.15, d=95.25, t=11.65, bore=6.35, rail=19.05, web=5.08, relief=5.30, raised=1.27):
    bottom = -t / 2
    top = t / 2 - raised
    floor = bottom + relief
    shoulder = w / 2 - rail
    outline = s3d.poly(
        [
            (-w / 2, bottom),
            (-shoulder, bottom),
            (-shoulder + relief, floor),
            (shoulder - relief, floor),
            (shoulder, bottom),
            (w / 2, bottom),
            (w / 2, top),
            (-w / 2, top),
        ]
    )
    plate = s3d.at(s3d.extrude(name, outline, d, both=True), rx=90)
    drill_rails(plate, bore, w - rail, floor, d)
    return plate


def drill_rails(plate, diameter, pitch, height, depth):
    frames = s3d.grid(2, 1, pitch, on=s3d.Frame((0, -depth / 2, height), (0, -1, 0)))
    return s3d.hole(plate, diameter, on=frames)


def part_b(
    name,
    w=216.14,
    d=50.14,
    h=127.25,
    wall=3.175,
    boss_d=25.64,
    boss_length=9.5,
    bevel=2.54,
    bore_d=6.35,
    curve_d=798.92,
    curve_y=419.43,
):
    fw = w - boss_d
    fh = h - boss_d
    body = s3d.extrude(name, s3d.rect(fw, d), fh, both=True)
    curved_front(body, curve_d, curve_y, w)
    mount = s3d.Frame((0, d / 2, 0), normal=(0, -1, 0), up=(0, 0, 1))
    frames = s3d.grid(2, 2, fw, fh, on=mount)
    pads = s3d.at(s3d.cylinder("pad", boss_d, boss_length), on=frames)
    taper = s3d.at(s3d.cone("bevel", boss_d, bevel, d2=boss_d - 2 * bevel), on=frames, z=boss_length)
    s3d.join(body, pads, taper)
    aperture(body, fw, fh, d, wall)
    s3d.hole(body, bore_d, on=frames)
    side_bores(body, fw, wall, bevel)
    flange_holes(body, fw, fh, d, wall)
    return body


def curved_front(ob, diameter, center_y, length):
    tool = s3d.extrude("front_radius", s3d.circle(diameter), length, both=True)
    s3d.cut(ob, s3d.at(tool, ry=90, y=center_y))


def aperture(ob, width, height, depth, wall):
    tool = s3d.extrude("opening", s3d.rect(width - 2 * wall, depth + 2 * wall), height - 2 * wall, both=True)
    s3d.cut(ob, tool)


def side_bores(ob, width, wall, bevel):
    right = s3d.Frame((width / 2, -6.02, -25.4), normal=(1, 0, 0))
    left = s3d.Frame((-width / 2, -6.02, -25.4), normal=(-1, 0, 0))
    s3d.hole(ob, 4 * wall, on=right, csk=(4 * wall + 2 * bevel, 90))
    s3d.hole(ob, 4 * wall, on=left, csk=(4 * wall + 2 * bevel, 90))


def flange_holes(ob, width, height, depth, wall):
    top = s3d.Frame((0, -depth / 2 + 2 * wall, height / 2))
    s3d.hole(ob, wall * 1.5, on=s3d.grid(2, 1, width - 4 * wall, on=top))
