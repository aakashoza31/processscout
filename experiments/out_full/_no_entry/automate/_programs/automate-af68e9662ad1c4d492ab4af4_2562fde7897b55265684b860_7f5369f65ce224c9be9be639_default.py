import sand3d as s3d


def ball_on_cube():
    cube_support = cube_support_body()
    spinning_sphere = ball(cube_support, "spinning_sphere", x=0.02, y=0.03, z=38.07)
    return s3d.assembly("ball_on_cube", cube_support, spinning_sphere)


def ball(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sphere = s3d.at(spinning_sphere_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", sphere, frame, kind="continuous")
    return sphere


def cube_support_body():
    cube_piece = s3d.transform(cube("cube_support_piece"), x=0.02, y=0.03, z=12.67, rz=32.39)
    return s3d.group("cube_support", cube_piece)


def spinning_sphere_body(name):
    sphere_piece = s3d.transform(sphere(f"{name}_piece"), rz=-90)
    return s3d.group(name, sphere_piece)


def sphere(name, d=25.4):
    ball = s3d.at(s3d.sphere(name, d), z=-d / 2)
    return ball


def cube(name):
    return s3d.extrude(name, s3d.rect(25.4, 25.4), 25.4, both=True)
