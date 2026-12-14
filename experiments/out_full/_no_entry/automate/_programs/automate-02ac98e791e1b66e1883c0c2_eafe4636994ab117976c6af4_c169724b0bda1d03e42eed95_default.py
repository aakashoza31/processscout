import sand3d as s3d


def pipe_clamp():
    fixed_half = fixed_half_body()
    sliding_half = half(fixed_half, "sliding_half", x=139.95, y=0.04, z=132.02, rx=90)
    return s3d.assembly("pipe_clamp", fixed_half, sliding_half)


def half(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_half = s3d.at(sliding_half_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_half, frame, kind="prismatic", range=(-3, 3))
    return sliding_half


def fixed_half_body():
    pipe_clamp_half_2 = pipe_clamp_half("pipe_clamp_half_2")
    pipe_clamp_half_2 = s3d.transform(pipe_clamp_half_2, x=-0.03, y=0.04, z=196.02, rx=0, ry=0, rz=0)
    return s3d.group("fixed_half", pipe_clamp_half_2)


def sliding_half_body(name):
    piece = pipe_clamp_half(f"{name}_piece")
    piece = s3d.transform(piece, x=-139.98, y=-68, z=0, rx=90, ry=0, rz=0)
    return s3d.group(name, piece)


def pipe_clamp_half(name, width=30, outer_d=260, inner_d=250):
    radius = outer_d / 2
    inner_radius = inner_d / 2
    center_z = -66
    foot_t = 5
    foot_len = (309.97 - outer_d) / 2
    band = s3d.revolve(
        name + "_band",
        [
            (inner_radius, -width / 2),
            (radius, -width / 2),
            (radius, width / 2),
            (inner_radius, width / 2),
        ],
        angle=180,
    )
    band = s3d.at(band, rx=90, z=center_z)
    foot = s3d.extrude(name + "_foot", s3d.rect(foot_len, width), foot_t, both=True)
    foot = s3d.at(foot, z=center_z + foot_t / 2)
    foot = s3d.at(foot, x=radius + foot_len / 2)
    other = s3d.transform(s3d.copy(foot), mirror="x")
    return s3d.join(band, foot, other)
