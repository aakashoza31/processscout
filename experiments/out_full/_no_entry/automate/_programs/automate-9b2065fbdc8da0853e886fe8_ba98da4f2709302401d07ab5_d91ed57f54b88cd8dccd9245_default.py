import math
import sand3d as s3d


def capped_tube():
    tube_mount = tube_mount_body()
    left_cap = tube_end(tube_mount, "left_cap")
    right_cap = tube_end(tube_mount, "right_cap", side=-1, piece_rz=8.23)
    return s3d.assembly("capped_tube", tube_mount, left_cap, right_cap)


def tube_end(parent, name, side=1, piece_rz=-37.22):
    frame = s3d.local(parent, 0.03, 1000 * side, 423.74, -90 * side, 0, 0)
    cap = s3d.at(cap_body(name, rz=piece_rz), on=frame)
    s3d.joint(f"{name}_spin", cap, frame, kind="continuous")
    return cap


def tube_mount_body():
    hollow_tube_piece = hollow_tube("tube_mount_piece")
    hollow_tube_piece = s3d.transform(hollow_tube_piece, x=0.03, y=0, z=423.74, rx=0, ry=0, rz=0)
    return s3d.group("tube_mount", hollow_tube_piece)


def cap_body(name, rz=-37.22):
    piece = end_cap(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=0, z=75, rx=180, ry=0, rz=rz)
    return s3d.group(name, piece)


def end_cap(name, d=558.8, h=150, thickness=14, knuckle=50, knuckle_d=458.8, sphere_d=1117.6):
    radius = sphere_d / 2
    centre_z = radius - h / 2
    ring_r = knuckle_d / 2
    centre_knuckle_z = centre_z - math.sqrt((radius - knuckle) ** 2 - ring_r**2)
    tangent_angle = math.degrees(math.atan2(centre_knuckle_z - centre_z, ring_r))
    profile = s3d.poly(
        [
            (0, -h / 2),
            s3d.arc(center=(0, centre_z), r=radius, start=-90, end=tangent_angle),
            s3d.arc(center=(ring_r, centre_knuckle_z), r=knuckle, start=tangent_angle, end=0),
            (d / 2, h / 2),
            (d / 2 - thickness, h / 2),
            (d / 2 - thickness, centre_knuckle_z),
            s3d.arc(center=(ring_r, centre_knuckle_z), r=knuckle - thickness, start=0, end=tangent_angle),
            s3d.arc(center=(0, centre_z), r=radius - thickness, start=tangent_angle, end=-90),
            (0, -h / 2),
        ]
    )
    return s3d.revolve(name, profile)


def hollow_tube(name):
    ob = s3d.extrude(name, s3d.circle(558.8), 2000.0, both=True)
    s3d.hole(ob, 534.8)
    return s3d.at(ob, rx=90)
