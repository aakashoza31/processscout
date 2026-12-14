import math

import sand3d as s3d


def hanger_hook_alone():
    b0 = hanger_hook_body()
    return s3d.assembly("hanger_hook_alone", b0)


def hanger_hook_body():
    return s3d.group(
        "hanger_hook_body",
        s3d.transform(hanger_hook("hanger_hook"), x=0, y=0, z=68.91, rx=0, ry=0, rz=0),
    )


def hanger_hook(
    name, width=296, depth=16, height=136, slope=17.5, wall_height=22, hook_radius=20, wire_d=3
):
    half = width / 2
    rise = half * math.tan(math.radians(slope))
    bottom = -height / 2
    axis_top = bottom + rise + wall_height
    arm = arm_half(name, half, depth, bottom, rise, axis_top, slope)
    other = s3d.transform(s3d.copy(arm), mirror="x")
    body = s3d.join(arm, other)
    roof = axis_top + depth / (2 * math.cos(math.radians(slope)))
    hook = bent_hook(hook_radius, wire_d, height / 2, roof)
    return s3d.join(body, hook)


def arm_half(name, half, depth, bottom, rise, axis_top, slope):
    outline = s3d.poly([(0, bottom + rise), (half, bottom), (half, axis_top - rise), (0, axis_top)])
    core = s3d.at(s3d.extrude(name, outline, depth, both=True), rx=90)
    length = half / math.cos(math.radians(slope))
    roof = s3d.at(
        s3d.extrude("round_roof", s3d.circle(depth), length + depth * 2),
        ry=90 + slope,
        x=-depth * math.cos(math.radians(slope)),
        z=axis_top + depth * math.sin(math.radians(slope)),
    )
    clip = s3d.at(
        s3d.extrude("end_planes", s3d.rect(half, depth * 2), length * 2, both=True), x=half / 2
    )
    roof = s3d.intersect(roof, clip)
    return s3d.join(core, roof)


def bent_hook(radius, diameter, top, bottom):
    bend = radius / 2
    center = top - radius - diameter / 2
    lower_center = center - math.sqrt((radius + bend) ** 2 - bend**2)
    tangent = math.degrees(math.acos(bend / (radius + bend)))
    stem = s3d.at(
        s3d.cylinder("stem", diameter, lower_center - bottom + diameter / 2),
        z=bottom - diameter / 2,
    )
    neck_path = s3d.at(
        s3d.arc(center=(bend, lower_center), r=bend, start=180, end=180 - tangent), rx=90
    )
    neck = s3d.wire("neck", neck_path, diameter)
    hook_path = s3d.at(s3d.arc(center=(0, center), r=radius, start=-tangent, end=160), rx=90)
    hook = s3d.wire("hook", hook_path, diameter)
    return s3d.join(stem, neck, hook)
