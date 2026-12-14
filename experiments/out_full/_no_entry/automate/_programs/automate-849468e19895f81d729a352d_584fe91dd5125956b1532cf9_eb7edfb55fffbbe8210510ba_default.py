import math
import sand3d as s3d


def pipe_clamp():
    pipe_support = pipe_support_body()
    clamp_carriage = carriage(pipe_support, "clamp_carriage", x=0.04, z=62.31, rx=-90)
    return s3d.assembly("pipe_clamp", pipe_support, clamp_carriage)


def pipe_support_body():
    hollow_pipe_piece = hollow_pipe("a hollow_pipe")
    hollow_pipe_piece = s3d.transform(hollow_pipe_piece, x=0.04, y=0, z=62.31, rx=0, ry=0, rz=0)
    return s3d.group("pipe_support", hollow_pipe_piece)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    clamp_carriage = s3d.at(clamp_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", clamp_carriage, frame, kind="prismatic", range=(-96.1, 73.9))
    return clamp_carriage


def clamp_carriage_body(name):
    upper = s3d.transform(upper_clamp_half(f"{name}_upper_clamp_half"), x=-0.03, y=-31.02, z=11.06, rx=90, ry=0, rz=0)
    lower = s3d.transform(lower_clamp_half(f"{name}_lower_clamp_half"), x=-0.03, y=31.16, z=11.06, rx=90, ry=0, rz=0)
    return s3d.group(name, upper, lower)


def upper_clamp_half(name, outer_d=115, width=15, bore_d=9, inner_d=54, bead_radius=50, base_z=-31.09):
    half = width / 2
    bead_r = outer_d / 2 - bead_radius
    profile = s3d.poly(
        [
            (inner_d / 2, -half),
            (bead_radius - bead_r, -half),
            s3d.arc((bead_radius, -half), bead_r, 180, 360),
            (outer_d / 2, half),
            s3d.arc((bead_radius, half), bead_r, 0, 180),
            (inner_d / 2, half),
        ]
    )
    body = s3d.revolve(name, profile, angle=180)
    body = rim_channels(body, bead_radius, half, bore_d)
    return s3d.at(body, rx=90, z=base_z)


def rim_channels(body, radius, axial, diameter):
    profile = s3d.poly([s3d.arc((radius, axial), diameter / 2, 0, 360)])
    channel = s3d.revolve("rim_channel", profile, angle=180)
    other = s3d.transform(s3d.copy(channel), mirror="z")
    return s3d.cut(body, channel, other)


def hollow_pipe(name):
    ob = s3d.extrude(name, s3d.circle(53.0), 200.0, both=True)
    s3d.hole(ob, 43.0)
    return s3d.at(ob, rx=90)


def lower_clamp_half(name, outer_d=115, width=15, inner_d=53, ring_d=100, channel_d=9, center_z=31.09):
    body = radial_band(name, inner_d / 2, outer_d / 2, width)
    lobe = radial_round("lobe", ring_d / 2, width / 2, width)
    twin = s3d.transform(s3d.copy(lobe), mirror="z")
    body = s3d.join(body, lobe, twin)
    groove = radial_round("channel", ring_d / 2, width / 2, channel_d)
    image = s3d.transform(s3d.copy(groove), mirror="z")
    body = s3d.cut(body, groove, image)
    return s3d.at(body, rx=-90, z=center_z)


def radial_band(name, inner_r, outer_r, width):
    profile = s3d.poly([(inner_r, -width / 2), (outer_r, -width / 2), (outer_r, width / 2), (inner_r, width / 2)])
    return s3d.revolve(name, profile, angle=180)


def radial_round(name, radius, offset, diameter):
    profile = s3d.poly([s3d.arc(center=(radius, offset), r=diameter / 2, start=0, end=360)])
    return s3d.revolve(name, profile, angle=180)
