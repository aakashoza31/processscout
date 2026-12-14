import math
import sand3d as s3d


def slide_shutter():
    shutter_support = shutter_support_body()
    curtain_carriage = carriage(shutter_support, "curtain_carriage", x=-11.6, y=-10.98, z=1.05, ry=-90)
    return s3d.assembly("slide_shutter", shutter_support, curtain_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    curtain = s3d.at(curtain_carriage_body(f"{name}_curtain"), on=frame)
    slide = s3d.joint(f"{name}_slide", curtain, frame, kind="prismatic", range=(-7.2, 7.2))
    return curtain


def shutter_support_body():
    shutter_piece = shutter("shutter_support_piece")
    shutter_piece = s3d.transform(shutter_piece, x=3.73, y=-0.03, z=1.67, rx=0, ry=0, rz=0)
    return s3d.group("shutter_support", shutter_piece)


def curtain_carriage_body(name):
    piece = curtain(f"{name}_piece")
    piece = s3d.transform(piece, x=1.5, y=10.95, z=-11.61, rx=0, ry=90, rz=0)
    return s3d.group(name, piece)


def curtain(name, w=72.45, d=21.9, h=5, t=1, neck=15.5, center=3.75, right_d=60, left_d=78.7, lip=5, radius=1, bore=5):
    left_r = left_d / 2
    right_r = right_d / 2
    a = neck / 2
    xl = center - math.sqrt(left_r * left_r - a * a)
    xr = center + math.sqrt(right_r * right_r - a * a)
    shoulder = d / 2
    outline = s3d.poly(
        [
            (xl, -a),
            (-shoulder, -a),
            (-shoulder, -d / 2),
            (shoulder, -d / 2),
            (shoulder, -a),
            (xr, -a),
            s3d.arc(
                center=(center, 0),
                r=right_r,
                start=-math.degrees(math.asin(a / right_r)),
                end=math.degrees(math.asin(a / right_r)),
            ),
            (shoulder, a),
            (shoulder, d / 2),
            (-shoulder, d / 2),
            (-shoulder, a),
            (xl, a),
            s3d.arc(
                center=(center, 0),
                r=left_r,
                start=180 - math.degrees(math.asin(a / left_r)),
                end=180 + math.degrees(math.asin(a / left_r)),
            ),
        ],
        fillet=radius,
    )
    plate = s3d.at(s3d.extrude(name, outline, t), z=-h / 2)
    plate = s3d.hole(plate, bore, on=(center, 0), csk=(bore + t * 0.8, 45))
    left = curved_lip("left", left_r, lip, neck, h, radius, center, 180)
    right = curved_lip("right", right_r, lip, neck, h, radius, center, 0)
    return s3d.join(plate, left, right)


def curved_lip(name, r, width, neck, h, rounding, center, angle):
    inner = r - width
    half = neck / 2
    outer_angle = math.degrees(math.asin(half / r))
    inner_angle = math.degrees(math.asin(half / inner))
    profile = s3d.poly(
        [
            (math.sqrt(r * r - half * half), -half),
            s3d.arc(center=(0, 0), r=r, start=-outer_angle, end=outer_angle),
            (math.sqrt(inner * inner - half * half), half),
            s3d.arc(center=(0, 0), r=inner, start=inner_angle, end=-inner_angle),
        ],
        fillet=rounding,
    )
    ob = s3d.extrude(name, profile, h)
    ob = s3d.fillet(ob, rounding, edges="top")
    return s3d.at(ob, x=center, z=-h / 2, rz=angle)


def shutter(
    name,
    d=50,
    t=3.25,
    rim_r=3.25,
    pitch_r=19.2,
    bore_d=3.2,
    counter_d=6,
    counter_depth=0.5,
    channel_w=22.4,
    channel_depth=1.25,
    throat_d=6,
    mouth_d=19,
):
    bottom = -t / 2
    top = t / 2
    ledge = bottom + channel_depth
    profile = s3d.poly(
        [
            (throat_d / 2, bottom),
            (d / 2, bottom),
            s3d.arc(center=(d / 2 - rim_r, bottom), r=rim_r, start=0, end=90),
            (mouth_d / 2, top),
            (throat_d / 2, ledge),
        ]
    )
    body = s3d.revolve(name, profile)
    body = mount_holes(body, bore_d, counter_d, counter_depth, pitch_r, top)
    body = underside_channel(body, d, channel_w, channel_depth, bottom)
    return body


def mount_holes(body, bore_d, counter_d, counter_depth, pitch_r, top):
    frames = s3d.ring(3, pitch_r, start=90).move(z=top)
    return s3d.hole(body, bore_d, on=frames, cbore=(counter_d, counter_depth))


def underside_channel(body, d, width, depth, bottom):
    return s3d.pocket(body, s3d.rect(d * 2, width), depth=depth, on=s3d.Frame((0, 0, bottom), normal=(0, 0, -1)))
