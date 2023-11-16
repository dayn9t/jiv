'''

FIXME: 想用BaseModel作为几何类型的基类, 尝试失败

from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, Field, validator, field_validator

"""https://docs.pydantic.dev/"""

class State(BaseModel):
    hp: int = 0
    mana: int = 0

    @field_validator('hp')
    def check_hp(cls, hp: int) -> int:
        if hp < 0:
            raise ValueError('hp < 0')
        return hp


class User(BaseModel):
    id: int
    name = 'John Doe'
    age: int = Field(10, gt=0, lt=100)
    signup_ts: Optional[datetime] = None
    friends: List[int] = []
    state: State = State()
    # image: Optional[ImageNda] = None


def main() -> None:
    external_data = {'id': '123', 'signup_ts': '2017-06-01 12:22', 'friends': [1, '2', b'3']}

    user = User(**external_data)  # TODO:只接受一个 ** 参数
    print(user)
    # > User id=123 name='John Doe' signup_ts=datetime.datetime(2017, 6, 1, 12, 22) friends=[1, 2, 3]
    print(user.id)
    # > 123

    user = User(id=1, age=10, signup_ts='2017-06-01 12:22')
    user.name = 'jack'
    s = user.json()  # TODO: 直接JSON支持
    print('json:', s)
    u1 = User.parse_raw(s)
    print('u1:', u1)


if __name__ == '__main__':
    main()
'''
