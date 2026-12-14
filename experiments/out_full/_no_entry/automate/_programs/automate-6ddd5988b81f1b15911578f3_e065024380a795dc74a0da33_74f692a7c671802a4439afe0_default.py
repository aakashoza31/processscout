import sand3d as s3d


def hinged_trough():
    bottom = bottom_body()
    hinged_leaf = hinge_leaf(bottom, "hinged_leaf", x=127.48, y=61.73, z=51.51, rx=90, ry=85, rz=90)
    return s3d.assembly("hinged_trough", bottom, hinged_leaf)


def hinge_leaf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    hinged_leaf = s3d.at(hinged_leaf_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", hinged_leaf, frame, kind="continuous")
    return hinged_leaf


def bottom_body():
    end_plate_1 = s3d.transform(end_plate("end_plate_1"), x=175.01, y=-5.58, z=52.39, rz=90)
    end_plate_2 = s3d.transform(end_plate("end_plate_2"), x=-166.31, y=-5.58, z=52.42, rz=90)
    piano_hinge_1 = s3d.transform(piano_hinge("piano_hinge_1"), x=-24.92, y=55.41, z=50.95, rx=-85)
    trough_piece = s3d.transform(trough("trough"), x=4.35, y=-5.58, z=35.69)
    return s3d.group("bottom_body", end_plate_1, end_plate_2, piano_hinge_1, trough_piece)


def hinged_leaf_body(name):
    hinge_pin_piece = s3d.transform(hinge_pin(f"{name}_hinge_pin"), z=-152.4, ry=90)
    piano_hinge_piece = s3d.transform(piano_hinge(f"{name}_piano_hinge"), x=-5.07, y=3.82, z=-152.4, ry=90, rz=-37)
    return s3d.group(name, hinge_pin_piece, piano_hinge_piece)


def hinge_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(1.59), 304.8, both=True), ry=90)


def end_plate(name, w=127, t=1.587, h=101.6, hole_d=3.175, corner_r=2.54):
    half = w / 2
    bottom = -h / 2
    shoulder = h / 2 - w * 0.275
    crest = w * 0.15
    outline = s3d.poly(
        [
            (-half + corner_r, bottom),
            (half - corner_r, bottom),
            s3d.arc(center=(half - corner_r, bottom + corner_r), r=corner_r, start=270, end=360),
            (half, shoulder),
            (crest, h / 2),
            (-crest, h / 2),
            (-half, shoulder),
            (-half, bottom + corner_r),
            s3d.arc(center=(-half + corner_r, bottom + corner_r), r=corner_r, start=180, end=270),
        ]
    )
    plate = s3d.at(s3d.extrude(name, outline, t, both=True), rx=90)
    return mounting_holes(plate, w, h, hole_d)


def mounting_holes(plate, w, h, diameter):
    frame = s3d.Frame(normal=(0, 1, 0), up=(0, 0, 1))
    side_rows = s3d.grid(2, 2, w * 0.9, h * 0.281, on=frame.move(z=-h * 0.109))
    plate = s3d.hole(plate, diameter, on=side_rows)
    bottom_row = s3d.grid(2, 1, w * 0.6, on=frame.move(z=-h / 2 + w * 0.05))
    return s3d.hole(plate, diameter, on=bottom_row)


def piano_hinge(name, length=304.8, thickness=3.18, width=15.88, pitch=12.7):
    leaf = s3d.extrude(name, s3d.rect(length, thickness), width, both=True)
    s3d.hole(leaf, 1.59, on=s3d.grid(24, 1, pitch).move(z=width / 2 - 6.35))
    return leaf


def trough(name, length=346.08, width=130.18, height=71.39, wall=1.59, end_height=20):
    floor_z = -height / 2 + wall / 2
    wall_z = -height / 2 + wall + (height - wall) / 2
    floor = s3d.transform(s3d.extrude("floor", s3d.rect(length, width), wall, both=True), z=floor_z)
    side = s3d.transform(
        s3d.extrude("side", s3d.rect(length, wall), height - wall, both=True),
        y=width / 2 - wall / 2,
        z=wall_z,
    )
    other_side = s3d.transform(s3d.copy(side), mirror="y")
    end = s3d.transform(
        s3d.extrude("end", s3d.rect(wall, width - 2 * wall), end_height, both=True),
        x=length / 2 - wall / 2,
        z=floor_z + end_height / 2,
    )
    other_end = s3d.transform(s3d.copy(end), mirror="x")
    body = s3d.join(floor, side, other_side, end, other_end)
    return body
