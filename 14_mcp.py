from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Microdegree Demo")

@mcp.tool()
def calculate_total(quantity: int, price: float) -> float:
    """Calculate total price"""
    return quantity * price

@mcp.tool()
def get_student(name: str)-> str:
    """Get information of the student"""

    students = {

        "pramod": "Python and Generative AI",
        "rahul": "Data Science",
        "anjali": "Machine Learning"
    }

    return students.get(
        name.lower(),
        "student not found"
    )

@mcp.tool()
def add_student(name: str, course: str)-> str:
    """Add a student to the demo system"""

    return f"Student {name} has been registered for the {course}"

if __name__ == "__main__":
    mcp.run()