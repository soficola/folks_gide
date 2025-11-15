import random

# Curated lists of adjectives and nouns for generating friendly IDs.
# These lists can be expanded or replaced as needed.

ADJECTIVES = [
    "adaptable", "adventurous", "affable", "affectionate", "agreeable",
    "ambitious", "amiable", "amicable", "amusing", "brave", "bright",
    "calm", "careful", "charming", "communicative", "compassionate",
    "conscientious", "considerate", "convivial", "courageous", "courteous",
    "creative", "decisive", "determined", "diligent", "diplomatic",
    "discreet", "dynamic", "easygoing", "emotional", "energetic",
    "enthusiastic", "exuberant", "fair-minded", "faithful", "fearless",
    "forceful", "frank", "friendly", "funny", "generous", "gentle",
    "good", "gregarious", "hard-working", "helpful", "honest", "humorous",
    "imaginative", "impartial", "independent", "intellectual", "intelligent",
    "intuitive", "inventive", "kind", "loving", "loyal", "modest",
    "neat", "nice", "optimistic", "passionate", "patient", "persistent",
    "pioneering", "philosophical", "placid", "plucky", "polite",
    "powerful", "practical", "pro-active", "quick-witted", "quiet",
    "rational", "reliable", "reserved", "resourceful", "romantic",
    "self-confident", "self-disciplined", "sensible", "sensitive",
    "shy", "sincere", "sociable", "straightforward", "sympathetic",
    "thoughtful", "tidy", "tough", "unassuming", "understanding",
    "versatile", "warmhearted", "willing", "witty"
]

NOUNS = [
    "aardvark", "albatross", "alligator", "alpaca", "ant", "anteater",
    "antelope", "ape", "armadillo", "donkey", "baboon", "badger", "barracuda",
    "bat", "bear", "beaver", "bee", "bison", "boar", "buffalo", "butterfly",
    "camel", "capybara", "caribou", "cassowary", "cat", "caterpillar",
    "cattle", "chamois", "cheetah", "chicken", "chimpanzee", "chinchilla",
    "chough", "clam", "cobra", "cockroach", "cod", "cormorant", "coyote",
    "crab", "crane", "crocodile", "crow", "curlew", "deer", "dinosaur",
    "dog", "dogfish", "dolphin", "dotterel", "dove", "dragonfly", "duck",
    "dugong", "dunlin", "eagle", "echidna", "eel", "eland", "elephant",
    "elk", "emu", "falcon", "ferret", "finch", "fish", "flamingo", "fly",
    "fox", "frog", "gaur", "gazelle", "gerbil", "giraffe", "gnat", "gnu",
    "goat", "goldfinch", "goldfish", "goose", "gorilla", "goshawk",
    "grasshopper", "grouse", "guanaco", "gull", "hamster", "hare", "hawk",
    "hedgehog", "heron", "herring", "hippopotamus", "hornet", "horse",
    "human", "hummingbird", "hyena", "ibex", "ibis", "jackal", "jaguar",
    "jay", "jellyfish", "kangaroo", "kingfisher", "koala", "komodo",
    "kookabura", "kouprey", "kudu", "lapwing", "lark", "lemur", "leopard",
    "lion", "llama", "lobster", "locust", "loris", "louse", "lyrebird",
    "magpie", "mallard", "manatee", "mandrill", "mantis", "marten", "meerkat",
    "mink", "mole", "mongoose", "monkey", "moose", "mouse", "mosquito",
    "mule", "narwhal", "newt", "nightingale", "octopus", "okapi", "opossum",
    "oryx", "ostrich", "otter", "owl", "ox", "oyster", "panther", "parrot",
    "partridge", "peafowl", "pelican", "penguin", "pheasant", "pig", "pigeon",
    "pony", "porcupine", "porpoise", "quail", "quelea", "quetzal", "rabbit",
    "raccoon", "rail", "ram", "rat", "raven", "red deer", "red panda",
    "reindeer", "rhinoceros", "rook", "salamander", "salmon", "sandpiper",
    "sardine", "scorpion", "seahorse", "seal", "shark", "sheep", "shrew",
    "skunk", "snail", "snake", "sparrow", "spider", "spoonbill", "squid",
    "squirrel", "starling", "stingray", "stinkbug", "stork", "swallow",
    "swan", "tapir", "tarsier", "termite", "tiger", "toad", "trout",
    "turkey", "turtle", "viper", "vulture", "wallaby", "walrus", "wasp",
    "weasel", "whale", "wolf", "wolverine", "wombat", "woodcock",
    "woodpecker", "worm", "wren", "yak", "zebra"
]


def generate_friendly_id(separator: str = "-") -> str:
    """
    Generates a human-readable, friendly identifier.

    The ID is composed of an adjective, a noun, and a two-digit number,
    joined by a separator.
    Example: "brave-badger-42"

    Args:
        separator (str): The character or string to use between parts of the ID.
                         Defaults to "-".

    Returns:
        str: A randomly generated friendly identifier.
    """
    adjective = random.choice(ADJECTIVES)
    noun = random.choice(NOUNS)
    number = random.randint(10, 99)

    return f"{adjective}{separator}{noun}{separator}{number}"
