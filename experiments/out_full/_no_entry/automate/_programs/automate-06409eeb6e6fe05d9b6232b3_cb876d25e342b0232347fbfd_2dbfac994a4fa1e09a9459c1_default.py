import math
import sand3d as s3d


def sliding_cone_assembly():
    fixed_cone = fixed_cone_body()
    sliding_cone = cone(fixed_cone, "sliding_cone", x=0.03, y=-148, z=96.5, rx=95.45)
    return s3d.assembly("sliding_cone_assembly", fixed_cone, sliding_cone)


def cone(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_cone = s3d.at(sliding_cone_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_cone, frame, kind="prismatic", range=(-188.1, 0))
    return sliding_cone


def fixed_cone_body():
    conical_disc_1 = conical_disc("conical_disc_1")
    conical_disc_1 = s3d.transform(conical_disc_1, x=0.03, y=93.6, z=117.75, rx=0, ry=0, rz=0)
    return s3d.group("fixed_cone", conical_disc_1)


def sliding_cone_body(name):
    piece = conical_disc(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=-1.79, z=-54.46, rx=-95.45, ry=0, rz=0)
    return s3d.group(name, piece)


def conical_disc(
    name,
    diameter=200.63,
    rear_d=123.64,
    neck_d=24.37,
    stem_d=29.69,
    head_d=83.06,
    tip_d=18.54,
    dish_angle=43.92,
    front_angle=72.03,
    stem_angle=5.45,
    head_angle=57.9,
    cap_angle=75.79,
    rear_angle=69.36,
    tip_angle=39.07,
    tilt=5.45,
):
    rim = diameter / 2
    rear = rear_d / 2
    neck = neck_d / 2
    stem = stem_d / 2
    head = head_d / 2
    tip = tip_d / 2
    rim_z = cone_length(rim - rear, dish_angle)
    neck_z = rim_z + cone_length(rim - neck, front_angle)
    stem_z = neck_z + cone_length(stem - neck, stem_angle)
    head_z = stem_z + cone_length(head - stem, head_angle)
    end_z = head_z + cone_length(head, cap_angle)
    tip_z = cone_length(rear - tip, rear_angle)
    start_z = tip_z - cone_length(tip, tip_angle)
    profile = [
        (0, start_z),
        (tip, tip_z),
        (rear, 0),
        (rim, rim_z),
        (neck, neck_z),
        (stem, stem_z),
        (head, head_z),
        (0, end_z),
    ]
    body = s3d.revolve(name, profile)
    sine = math.sin(math.radians(tilt))
    cosine = math.cos(math.radians(tilt))
    y_low = min(z * cosine - r * sine for r, z in profile)
    y_high = max(z * cosine + r * sine for r, z in profile)
    z_low = min(z * sine - r * cosine for r, z in profile)
    z_high = max(z * sine + r * cosine for r, z in profile)
    return s3d.at(body, rx=tilt - 90, y=-(y_low + y_high) / 2, z=-(z_low + z_high) / 2)


def cone_length(radial_change, angle):
    return radial_change / math.tan(math.radians(angle))
