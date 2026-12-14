import math
import sand3d as s3d


def eye_linkage():
    fixed_eye = fixed_eye_body()
    tube_member = member(fixed_eye, "tube_member", x=0.27, y=-53.57, z=8.62, rx=-118.29, ry=32.28, rz=164.29)
    terminal_eye = eye(tube_member, "terminal_eye", z=-122.74, rz=-124.85)
    return s3d.assembly("eye_linkage", fixed_eye, tube_member, terminal_eye)


def member(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    tube_member = s3d.at(tube_member_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", tube_member, frame, kind="continuous")
    return tube_member


def eye(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    terminal_eye = s3d.at(terminal_eye_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", terminal_eye, frame, kind="continuous")
    return terminal_eye


def fixed_eye_body():
    mounting_eyelet_piece = mounting_eyelet("mounting_eyelet_piece")
    mounting_eyelet_piece = s3d.transform(
        mounting_eyelet_piece, x=0.29, y=-56.23, z=7.45, rx=178.15, ry=66.37, rz=88.31
    )
    return s3d.group("fixed_eye", mounting_eyelet_piece)


def tube_member_body(name):
    connecting_tube_piece = connecting_tube(f"{name}_piece")
    connecting_tube_piece = s3d.transform(connecting_tube_piece, x=0, y=0, z=-60, rx=90, ry=0, rz=0)
    return s3d.group(name, connecting_tube_piece)


def terminal_eye_body(name):
    end_eyelet_piece = end_eyelet(f"{name}_piece")
    end_eyelet_piece = s3d.transform(end_eyelet_piece, x=0, y=0, z=1.37, rx=180, ry=0, rz=0)
    return s3d.group(name, end_eyelet_piece)


def mounting_eyelet(
    name,
    width=9.53,
    thick=3.18,
    height=15.27,
    bore_d=5,
    stem_d=4.75,
    stem_length=4.72,
    eye_z=2.87,
    shoulder_x=7.84,
    shoulder_z=-2.54,
    notch_d=1.02,
):
    bottom = -height / 2
    shoulder_bottom = bottom + stem_length
    radius = width / 2
    angle = math.degrees(math.atan2(eye_z - shoulder_z, shoulder_x))
    neck_x = shoulder_x - radius
    outline = s3d.poly(
        [
            s3d.arc(center=(0, eye_z), r=radius, start=-angle, end=180 + angle),
            s3d.arc(center=(-shoulder_x, shoulder_z), r=radius, start=angle, end=0),
            (-neck_x, shoulder_bottom),
            (neck_x, shoulder_bottom),
            (neck_x, shoulder_z),
            s3d.arc(center=(shoulder_x, shoulder_z), r=radius, start=180, end=180 - angle),
        ]
    )
    eye = s3d.at(s3d.extrude(name, outline, thick, both=True), rx=90)
    stem = s3d.at(s3d.cylinder("stem", stem_d, stem_length), z=bottom)
    clip = s3d.at(s3d.box("flats", width, thick, stem_length), z=bottom)
    stem = s3d.intersect(stem, clip)
    eye = s3d.join(eye, stem)
    eye = s3d.hole(eye, bore_d, on=s3d.Frame((0, 0, eye_z), normal=(0, 1, 0)))
    return edge_notches(eye, notch_d, stem_length, shoulder_bottom - notch_d / 2)


def edge_notches(ob, diameter, spacing, height):
    return s3d.hole(ob, diameter, on=s3d.grid(2, 1, spacing, on=s3d.Frame((0, 0, height), normal=(0, 1, 0))))


def connecting_tube(name):
    ob = s3d.extrude(name, s3d.circle(6.35), 120.0, both=True)
    s3d.hole(ob, 4.93)
    return s3d.at(ob, rx=90)


def end_eyelet(
    name,
    width=8.98,
    thick=3.175,
    height=12.59,
    bore=6.35,
    ring_z=1.81,
    shoulder_z=-1.37,
    relief_d=1.02,
    relief_pitch=4.92,
    skin=0.01,
):
    ring = s3d.extrude(name, s3d.circle(width), thick, both=True)
    ring = s3d.hole(ring, bore)
    ring = s3d.at(ring, rx=90, z=ring_z)
    ring = s3d.split(ring, s3d.Frame((0, 0, shoulder_z)), keep="above")
    stem_w = relief_pitch - relief_d
    stem_h = shoulder_z + height / 2
    stem = open_stem(stem_w, thick, stem_h, skin)
    stem = s3d.at(stem, z=shoulder_z - stem_h / 2)
    return s3d.join(ring, stem)


def open_stem(width, thick, height, skin):
    stem = s3d.extrude("stem", s3d.rect(width, thick), height, both=True)
    return s3d.shell(stem, skin, open="+X -X")
