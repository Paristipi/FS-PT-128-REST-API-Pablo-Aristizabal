from flask import Blueprint, jsonify, request
from models import User, db, Character, Location

api = Blueprint("api",__name__)

#Gets a list of all the characters in the database.
@api.route("/characters",methods=["GET"])
def get_characters():
    characters = Character.query.all()
    response = [character.serialize() for character in characters]
    print(characters)
    return jsonify(response), 200

#Gets one single character's information.
@api.route("/characters/<int:character_id>",methods=["GET"])
def get_character(character_id):
    character = Character.query.get(character_id)
    if not character:
        return jsonify({"error": "Character not found"}), 404
    return jsonify(character.serialize()), 200

#Gets a list of all the locations in the database.
@api.route("/locations",methods=["GET"])
def get_locations():
    locations = Location.query.all()
    response = [location.serialize() for location in locations]
    print(locations)
    return jsonify(response), 200

#Gets one single location's information.   
@api.route("/locations/<int:location_id>",methods=["GET"])
def get_location(location_id):
    location = Location.query.get(location_id)
    if not location:
        return jsonify({"error": "Location not found"}), 404
    return jsonify(location.serialize()), 200

#Gets a list of all the users.
@api.route("/users", methods = ["GET"])
def get_users():
    users = User.query.all()
    response = [user.serialize() for user in users]
    print(users)
    return jsonify(response), 200

#Gets one single user's information.  
@api.route("/users/<int:user_id>", methods = ["GET"])
def get_user(user_id):
    user = User.query.get(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404
    return jsonify(user.serialize()), 200

#Gets all the favorites that belong to one single user.
@api.route('/users/<int:id>/favorites', methods=['GET'])
def get_favorites(id):
    user = User.query.get(id)
    return jsonify(user.serialize_favorites()), 200

#Adds a new favorite location to one single user
@api.route('/users/<int:id>/locations/<int:location_id>', methods=['POST'])
def add_favorite_location(id, location_id):
    user = User.query.get(id)
    location = Location.query.get(location_id)

    if location in user.favorite_locations:
        return ({"This location is already a favorite"}), 400
    user.favorite_locations.append(location)
    db.session.commit()
    return jsonify({"Location added succesfully"}), 201

#Adds a new favorite character to one single user
@api.route('/users/<int:id>/characters/<int:character_id>', methods=['POST'])
def add_favorite_character(id, character_id):
    user = User.query.get(id)
    character = Character.query.get(character_id)

    if character in user.favorite_characters:
        return ({"This character is already a favorite"}), 400
    user.favorite_characters.append(character)
    
    db.session.commit()
    return jsonify({"Character added succesfully"}), 201

#Delets a favorite character from one single user
@api.route('/users/<int:id>/characters/<int:character_id>', methods=['DELETE'])
def delete_character_fav(id, character_id):
    user = User.query.get(id)
    character = Character.query.get(character_id)

    if not user or not character:
        return jsonify({"error": "User or Character not found"}), 404
    
    if character in user.favorite_characters:
        user.favorite_characters.remove(character)
        return jsonify({"Deleted successfully"}), 200
    
#Delets a favorite location from one single user    
@api.route('/users/<int:id>/locations/<int:location_id>', methods=['DELETE'])
def delete_location_fav(id, location_id):
    user = User.query.get(id)
    location = Location.query.get(location_id)

    if not user or not location:
        return jsonify({"error": "User or Location not found"}), 404
    
    if location in user.favorite_locations:
        user.favorite_locations.remove(location)
        return jsonify({"Deleted successfully"}), 200

#Creates a new user
@api.route("/users", methods=["POST"])
def create_user():
    data = request.get_json()
    if not data.get("email") or not data.get ("password"):
        return jsonify({"error": "All fields required"}), 400
    
    new_user = User(
        email = data["email"],
        password = data["password"]
    )

    db.session.add(new_user)
    db.session.commit()
    return jsonify(new_user.serialize()), 201