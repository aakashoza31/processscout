import sand3d as s3d
import math


def wooden_bench():
    bench_structure = bench_structure_body()
    first_button = button(bench_structure, "first_button", x=3.55, y=-51.66, z=166.6)
    second_button = button(bench_structure, "second_button", x=3.55, y=-61.82, z=166.6)
    center_button = knob(bench_structure, "center_button", x=3.55, y=-56.74, z=166.6)
    return s3d.assembly("wooden_bench", bench_structure, first_button, second_button, center_button)


def button(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    button = s3d.at(button_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", button, frame, kind="continuous")
    return button


def knob(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    knob = s3d.at(center_button_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", knob, frame, kind="continuous")
    return knob


def bench_structure_body():
    end_block_piece = s3d.transform(end_block("end_block"), x=29.64, y=-56.74, z=157.09, ry=-9.13)
    bench_platform_piece = s3d.transform(bench_platform("bench_platform"), y=1.68, z=68.56)
    funnel_piece = s3d.transform(funnel("funnel"), y=-56.74, z=129.77)
    wire_handle_piece = s3d.transform(wire_handle("wire_handle"), x=30.47, y=-56.74, z=171.26)
    retaining_ring_piece = s3d.transform(retaining_ring("retaining_ring"), y=-56.74, z=166.07)
    perforated_post_piece = s3d.transform(perforated_post("perforated_post"), x=0.38, y=-56.74, z=132.63, rz=180)
    return s3d.group(
        "bench_structure",
        end_block_piece,
        bench_platform_piece,
        funnel_piece,
        wire_handle_piece,
        retaining_ring_piece,
        perforated_post_piece,
    )


def button_body(name):
    piece = s3d.transform(rod(f"{name}_piece", d=2.54, length=6.35), z=3.17)
    return s3d.group(name, piece)


def center_button_body(name):
    piece = s3d.transform(rod(f"{name}_piece", d=5.08, length=6.35), z=3.17)
    return s3d.group(name, piece)


def end_block(name):
    return s3d.extrude(name, s3d.rect(27.94, 7.62), 12.7, both=True)


def bench_platform(name, length=762, depth=198.12, height=137.16, timber=15.24):
    low_width = 81.28
    high_width = 76.2
    middle_width = 57.15
    middle_y = 3.805
    low_y = -depth / 2 + low_width / 2
    high_y = depth / 2 - high_width / 2
    low_top = height / 2 - 3 * timber
    low = plank(name, length, low_width, timber, low_y, low_top)
    high = plank("high", length, high_width, timber, high_y, height / 2)
    middle = plank("middle", length, middle_width, timber, middle_y, -timber / 2)
    support = trestle(timber, height, low_top, -58.42, 55.88)
    supports = s3d.at(support, on=s3d.grid(3, 1, length / 2 - 4.5 * timber))
    return s3d.join(low, high, middle, supports)


def plank(name, length, width, thickness, y, top):
    return s3d.at(s3d.extrude(name, s3d.rect(length, width), thickness, both=True), y=y, z=top - thickness / 2)


def trestle(t, height, low_top, low_y, high_y):
    bottom = -height / 2
    low_height = low_top - t - bottom
    high_height = height - t
    low_leg = s3d.at(s3d.extrude("low_leg", s3d.rect(t, t), low_height), y=low_y, z=bottom)
    high_leg = s3d.at(s3d.extrude("high_leg", s3d.rect(t, t), high_height), y=high_y, z=bottom)
    cross = s3d.at(s3d.extrude("cross", s3d.rect(t, high_y - low_y), t), y=(high_y + low_y) / 2, z=-2.5 * t)
    return s3d.join(low_leg, high_leg, cross)


def funnel(name, h=78.74, mouth_d=69.85, outlet_d=25.4, outer_outlet_d=31.75, lip_d=76.2, lip_r=2.54, half_angle=16.26):
    bottom = -h / 2 + lip_r
    top = h / 2
    lip_radius = lip_d / 2
    profile = s3d.poly(
        [
            (mouth_d / 2, bottom),
            (lip_radius - lip_r, bottom),
            s3d.arc(center=(lip_radius, bottom), r=lip_r, start=180, end=450 + half_angle),
            (outer_outlet_d / 2, top),
            (outlet_d / 2, top),
        ]
    )
    return s3d.revolve(name, profile)


def wire_handle(name, w=58.42, d=3.81, h=27.45):
    return s3d.wire(name, handle_curve(w, h), d)


def handle_curve(w, h):
    stations = [
        (w * -0.46, 0, h * -0.075),
        (w * -0.465, 0, h * 0.15),
        (w * -0.40, 0, h * 0.32),
        (w * -0.24, 0, h * 0.425),
        (0, 0, h * 0.32),
        (w * 0.14, 0, h * 0.02),
        (w * 0.24, 0, h * -0.105),
        (w * 0.34, 0, h * 0.04),
        (w * 0.40, 0, h * 0.03),
        (w * 0.46, 0, h * -0.17),
        (w * 0.46, 0, h * -0.34),
        (w * 0.34, 0, h * -0.42),
        (w * 0.225, 0, h * -0.44),
    ]
    return s3d.spline(stations)


def retaining_ring(name, outer_d=25.4, inner_top_d=19.05, inner_bottom_d=22.23, height=6.15, angle=14.48):
    half = height / 2
    outer_r = outer_d / 2
    inner_top_r = inner_top_d / 2
    inner_bottom_r = inner_bottom_d / 2
    profile = [(inner_top_r, half), (outer_r, half), (inner_bottom_r, -half)]
    return s3d.revolve(name, profile)


def perforated_post(name, width=19.05, height=73.03, bore=2.54):
    radius = width / 2
    shaft_h = height - radius
    shaft_z = (height - shaft_h) / 2
    shaft = s3d.at(s3d.extrude(name + "_shaft", s3d.circle(width), shaft_h, both=True), z=shaft_z)
    ball = s3d.at(s3d.sphere(name + "_end", width), z=-height / 2)
    post = s3d.join(shaft, ball)
    top = s3d.bbox(post, "+Z")
    s3d.hole(post, bore, depth=bore, on=top.move(x=-3.17, y=5.08))
    s3d.hole(post, bore, depth=bore, on=top.move(x=-3.17, y=-5.08))
    s3d.hole(post, 5.08, depth=bore, on=top.move(x=-3.17))
    return post


def rod(name, d, length):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True))
