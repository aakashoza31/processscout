import sand3d as s3d

X_LENGTH = 77.0
Y_LENGTH = 55.0
WALL = 2.54
HEIGHT = 27.0


def rails(z):
    left = s3d.at(s3d.box("side rail", WALL, Y_LENGTH, WALL), x=-(X_LENGTH - WALL) / 2, z=z)
    right = s3d.at(s3d.box("side rail", WALL, Y_LENGTH, WALL), x=(X_LENGTH - WALL) / 2, z=z)
    front = s3d.at(s3d.box("end rail", X_LENGTH - 2 * WALL, WALL, WALL), y=-(Y_LENGTH - WALL) / 2, z=z)
    back = s3d.at(s3d.box("end rail", X_LENGTH - 2 * WALL, WALL, WALL), y=(Y_LENGTH - WALL) / 2, z=z)
    return [left, right, front, back]

bottom = rails(0)
top = rails(HEIGHT - WALL)
posts = s3d.at(s3d.box("corner post", WALL, WALL, HEIGHT), on=s3d.grid(2, 2, X_LENGTH - WALL, Y_LENGTH - WALL), x=0, y=0, z=0)
frame = s3d.join(bottom[0], *(bottom[1:] + top + [posts]))