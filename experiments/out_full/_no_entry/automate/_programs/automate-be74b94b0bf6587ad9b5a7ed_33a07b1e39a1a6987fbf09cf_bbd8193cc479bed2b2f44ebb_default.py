import sand3d as s3d
import math


def heating_coil_assembly():
    coil = coil_body()
    left = spring_end_fitting(coil, "left", x=245.41, y=757.16, z=399.03, rz=180)
    right = spring_end_fitting(
        coil,
        "right",
        x=-102.07,
        y=-742.84,
        z=138.61,
        ry=-90,
        rz=180,
        elbow_piece_ry=0,
        elbow_range=(-282, 294.9),
        terminal_piece_ry=0,
        terminal_range=(-87.7, 0),
        terminal_rx=90,
        terminal_x=-51,
        terminal_z=51,
    )
    return s3d.assembly("heating_coil_assembly", coil, left, right)


def spring_end_fitting(
    parent,
    stem,
    x=0,
    y=0,
    z=0,
    rx=0,
    ry=0,
    rz=0,
    elbow_piece_ry=-90,
    elbow_range=(-295.5, 281.4),
    terminal_piece_ry=-90,
    terminal_x=-138.66,
    terminal_z=36.66,
    terminal_rx=-90,
    terminal_range=(0, 87.7),
):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    elbow = s3d.at(pipe_elbow_body(f"{stem}_elbow", ry=elbow_piece_ry), on=frame)
    s3d.joint(f"{stem}_elbow_slide", elbow, frame, kind="prismatic", range=elbow_range)
    s3d.joint(f"{stem}_elbow_spin", elbow, frame, kind="continuous")
    terminal_frame = s3d.local(elbow, terminal_x, 0, terminal_z, terminal_rx, 0, -90)
    terminal = s3d.at(pipe_elbow_body(f"{stem}_terminal", ry=terminal_piece_ry), on=terminal_frame)
    s3d.joint(f"{stem}_terminal_slide", terminal, terminal_frame, kind="prismatic", range=terminal_range)
    s3d.joint(f"{stem}_terminal_spin", terminal, terminal_frame, kind="continuous")
    return s3d.assembly(stem, elbow, terminal, elbow=elbow, terminal=terminal)


def coil_body():
    heating_coil_piece = heating_coil("heating_coil")
    heating_coil_piece = s3d.transform(heating_coil_piece, x=-51.77, y=7.16, z=435.8, rx=90)
    return s3d.group("coil", heating_coil_piece)


def pipe_elbow_body(name, ry=-90):
    piece = pipe_elbow(f"{name}_piece")
    piece = s3d.transform(piece, x=-7.17, y=0, z=43.83, ry=ry, rz=180)
    return s3d.group(name, piece)


def heating_coil(name, d=664.5, height=1560.16):
    wire_d = d / 16
    radius = (d - wire_d) / 2
    turns = 11
    pitch = height / turns
    path = s3d.helix(2 * radius, pitch, height - wire_d)
    coil = s3d.wire(name, path, wire_d)
    return s3d.at(coil, z=-height / 2 + wire_d / 2)


def pipe_elbow(name, bend_d=102, outer_r=30, inner_r=26.09, end_offset=43.83):
    bend = curved_tube(name, bend_d / 2, outer_r, inner_r)
    return s3d.at(bend, rx=90, rz=180, x=end_offset, z=-end_offset)


def curved_tube(name, radius, outer_r, inner_r):
    section = s3d.poly(
        [
            (radius + outer_r, 0),
            s3d.arc(center=(radius, 0), r=outer_r, start=0, end=360),
            (radius + inner_r, 0),
            s3d.arc(center=(radius, 0), r=inner_r, start=360, end=0),
        ]
    )
    return s3d.revolve(name, section, angle=90)
