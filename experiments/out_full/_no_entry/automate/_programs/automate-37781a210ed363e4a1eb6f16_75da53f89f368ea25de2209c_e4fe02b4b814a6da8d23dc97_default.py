import math
import sand3d as s3d


def rack_and_pinion():
    frame_ = frame_body()
    pinion_rotor = gear(frame_, "pinion_rotor", x=0.01, y=0.02, z=8.5)
    return s3d.assembly("rack_and_pinion", frame_, pinion_rotor)


def gear(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pinion_rotor = s3d.at(pinion_rotor_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", pinion_rotor, frame, kind="continuous")
    return pinion_rotor


def frame_body():
    rack_piece = s3d.transform(rack("frame_rack"), x=0.8, y=0.02, z=5.5, rx=0, ry=0, rz=0)
    rack_guide_piece = s3d.transform(rack_guide("frame_rack_guide"), x=0.01, y=0.02, z=7.5, rx=0, ry=0, rz=0)
    return s3d.group("frame", rack_piece, rack_guide_piece)


def pinion_rotor_body(name):
    piece = s3d.transform(pinion(f"{name}_piece"), x=-0.01, y=0.75, z=-2, rx=0, ry=0, rz=0.96)
    return s3d.group(name, piece)


def pinion(
    name,
    diameter=14,
    thickness=4,
    bore_d=3,
    tip_d=17,
    tooth_count=5,
    pitch=30,
    tip_half_angle=4,
    root_half_angle=8,
    centre_y=-0.75,
):
    core = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    core = s3d.hole(core, bore_d)
    core = add_teeth(
        core,
        diameter / 2,
        tip_d / 2,
        thickness,
        tooth_count,
        pitch,
        tip_half_angle,
        root_half_angle,
    )
    return s3d.at(core, y=centre_y)


def add_teeth(core, root_r, tip_r, thickness, count, pitch, tip_angle, root_angle):
    a = math.radians(root_angle)
    b = math.radians(tip_angle)
    outline = s3d.poly(
        [
            (root_r * math.cos(a), -root_r * math.sin(a)),
            (tip_r * math.cos(b), -tip_r * math.sin(b)),
            s3d.arc(center=(0, 0), r=tip_r, start=-tip_angle, end=tip_angle),
            (root_r * math.cos(a), root_r * math.sin(a)),
        ]
    )
    tooth = s3d.extrude("tooth", outline, thickness, both=True)
    teeth = s3d.at(tooth, on=s3d.ring(count, 0, start=90 - (count - 1) * pitch / 2, angle=(count - 1) * pitch))
    return s3d.join(core, teeth)


def rack(
    name,
    w=52,
    d=22,
    h=6,
    end=4,
    opening_d=14,
    root_d=17,
    pitch=3.8,
    count=11,
    notch_w=2.2,
    crest_w=1.2,
    relief=2,
):
    base = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    s3d.cut(base, s3d.extrude("opening", s3d.rect(w - 2 * end, opening_d), h + 2, both=True))
    cut_teeth(base, h, opening_d, root_d, pitch, count, notch_w, crest_w, w / 2 - end - relief)
    tool = s3d.extrude("end relief", s3d.rect(end, opening_d), relief)
    tool = s3d.at(tool, x=(w - end) / 2, z=-h / 2)
    other = s3d.transform(s3d.copy(tool), mirror="x")
    return s3d.cut(base, tool, other)


def cut_teeth(base, h, opening_d, root_d, pitch, count, notch_w, crest_w, start):
    profile = s3d.poly(
        [
            (-notch_w / 2, opening_d / 2),
            (-crest_w / 2, root_d / 2),
            (crest_w / 2, root_d / 2),
            (notch_w / 2, opening_d / 2),
        ]
    )
    tool = s3d.extrude("tooth spaces", profile, h + 2, both=True)
    twin = s3d.transform(s3d.copy(tool), mirror="y")
    frames = s3d.grid(count, 1, pitch).move(x=-start + (count - 1) * pitch / 2)
    s3d.cut(base, s3d.at(tool, on=frames), s3d.at(twin, on=frames))


def rack_guide(
    name,
    length=100,
    width=35,
    height=15,
    wall=2.5,
    floor=4.5,
    track_width=4,
    track_pitch=18,
    track_depth=2,
    pin_d=3,
    pin_height=4,
):
    body = s3d.extrude(name, s3d.rect(length, width), height, both=True)
    s3d.pocket(
        body,
        s3d.rect(length - 2 * wall, width - 2 * wall),
        depth=height - floor,
        on=body.face("top"),
    )
    recessed_tracks(body, length - 2 * wall, track_width, track_pitch, track_depth, -height / 2 + floor)
    pin = s3d.at(s3d.cylinder("pin", pin_d, pin_height), z=-height / 2 + floor)
    return s3d.join(body, pin)


def recessed_tracks(body, length, width, pitch, depth, floor_z):
    frames = s3d.grid(1, 2, py=pitch, on=s3d.Frame((0, 0, floor_z)))
    s3d.pocket(body, s3d.rect(length, width), depth=depth, on=frames)
