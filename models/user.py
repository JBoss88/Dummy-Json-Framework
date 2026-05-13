from pydantic import BaseModel


class Hair(BaseModel):
    color: str
    type: str


class Coordinates(BaseModel):
    lat: float
    lng: float


class Address(BaseModel):
    address: str
    city: str
    state: str
    stateCode: str
    postalCode: str
    coordinates: Coordinates
    country: str


class Bank(BaseModel):
    cardExpire: str
    cardNumber: str
    cardType: str
    currency: str
    iban: str


class Company(BaseModel):
    department: str
    name: str
    title: str
    address: Address


class Crypto(BaseModel):
    coin: str
    wallet: str
    network: str


class User(BaseModel):
    id: int
    firstName: str
    lastName: str
    maidenName: str
    age: int
    gender: str
    email: str
    phone: str
    username: str
    password: str
    birthDate: str
    image: str
    bloodGroup: str
    height: float
    weight: float
    eyeColor: str
    hair: Hair
    ip: str
    address: Address
    macAddress: str
    university: str
    bank: Bank
    company: Company
    ein: str
    ssn: str
    userAgent: str
    crypto: Crypto
    role: str


class UsersListResponse(BaseModel):
    users: list[User]
    total: int
    skip: int
    limit: int


class LoginResponse(BaseModel):
    id: int
    username: str
    email: str
    firstName: str
    lastName: str
    gender: str
    image: str
    accessToken: str
    refreshToken: str
