import sand3d as s3d


def pendulum():
    fixed_support = fixed_support_body()
    moving_pendulum = spinning_pendulum(
        fixed_support, "moving_pendulum", x=-55.19, y=-2.5, z=150.02, rx=90, ry=61.14, rz=180
    )
    return s3d.assembly("pendulum", fixed_support, moving_pendulum)


def spinning_pendulum(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    moving_pendulum = s3d.at(moving_pendulum_body(name), on=frame)
    s3d.joint(f"{name}_spin", moving_pendulum, frame, kind="continuous")
    return moving_pendulum


def fixed_support_body():
    support_post = s3d.at(support_post_part("support_post"), x=-55.19, y=0, z=150.02, rx=0, ry=0, rz=0)
    return s3d.group("fixed_support", support_post)


def moving_pendulum_body(name):
    pendulum_bob = s3d.transform(pendulum_bob_part(f"{name}_pendulum_bob"), x=0, y=-124.99, z=2.5, rx=90, ry=0, rz=0)
    pendulum_rod = s3d.transform(pendulum_rod_part(f"{name}_pendulum_rod"), x=0, y=-54.99, z=2.5, rx=0, ry=90, rz=90)
    return s3d.group(name, pendulum_bob, pendulum_rod)


def support_post_part(name):
    return s3d.extrude(name, s3d.rect(30.0, 5.0), 300.0, both=True)


def pendulum_bob_part(name):
    return s3d.at(s3d.extrude(name, s3d.circle(30.0), 20.0, both=True))


def pendulum_rod_part(name, w=5, d=10, length=120, bore_d=5):
    rod = s3d.extrude(name, s3d.rect(w, d), length, both=True)
    s3d.hole(rod, bore_d, on=s3d.local(rod, 0, 0, 54.99, 0, 90, 0), depth=w)
    return rod
