def parse_address(address):
  street, city, state_zip = address.rsplit(",", 2)
  print(f"street: {street}, city: {city}, state_zip: {state_zip}")
  state, zip_code = state_zip.split()
  return {
    "street": street.strip(),
    "city": city.strip(),
    "state": state,
    "zip": zip_code,
  }
