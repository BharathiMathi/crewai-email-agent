from fastmcp import FastMCP

mcp = FastMCP("mcp-demo-tool")

@mcp.tool()
def email_signature_generator(name: str, title: str, email: str) -> str:
    """
    Generate a professional email signature.

    Args:
        name (str): Full name of the person.
        title (str): Job title of the person.
        email (str): Email address of the person.

    Returns:
        str: A formatted email signature.
    """
    signature = f"""
    Best regards,
    
    {name}
    {title}
    Email: {email}
    """
    return signature.strip()

@mcp.tool()
def calculate_bmi(weight_kg: float, height_m: float) -> float:
    """
    Calculate Body Mass Index (BMI).

    Args:
        weight_kg (float): Weight in kilograms.
        height_m (float): Height in meters.

    Returns:
        float: Calculated BMI.
    """
    bmi = weight_kg / (height_m ** 2)
    return round(bmi, 2)



def main():
    mcp.run(transport="streamable-http", host="localhost", port=8083)


if __name__ == "__main__":
    main()
