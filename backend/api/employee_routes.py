########## KEYWORD FINE
# from fastapi import APIRouter, Query
# import pandas as pd
# from backend.models.employee_model import Employee
# from backend.services.vector_store import query_employee_embeddings


# router = APIRouter(prefix="/employees", tags=["Employees"])

# employee_df = pd.read_csv("backend\data\employee_dataset.csv")

# @router.get("/search", response_model=list[Employee])
# async def search_employees(
#     skills: str = Query(None, description="Comma separated skills"),
#     min_experience: int = Query(0, description="Minimum years of experience"),
#     project: str = Query(None, description="Project keyword")
# ):
#     df = employee_df.copy()

#     # Filter by skills if provided
#     if skills:
#         skill_list = [s.strip().lower() for s in skills.split(",")]
#         df = df[df['skills'].apply(lambda x: any(sk in str(x).lower() for sk in skill_list))]

#     # Filter by minimum experience
#     df = df[df['experience_years'] >= min_experience]

#     # Filter by project keyword if provided
#     if project:
#         df = df[df['projects'].apply(lambda x: project.lower() in str(x).lower())]

#     # Convert rows to Employee Pydantic models
#     results = []
#     for _, row in df.iterrows():
#         results.append(Employee(
#             name=row['name'],
#             skills=row['skills'],
#             experience_years=row['experience_years'],
#             projects=row['projects'],
#             availability=row['availability']
#         ))
    
#     return results

############# SEMANTIC FINE
# from fastapi import APIRouter, Query
# from backend.models.employee_model import Employee
# from backend.services.vector_store import query_employee_embeddings

# router = APIRouter(prefix="/employees", tags=["Employees"])

# @router.get("/search", response_model=list[Employee])
# async def search_employees(
#     skills: str = Query(None, description="Search employees by skill or query text"),
#     min_experience: int = Query(0, description="Minimum years of experience")
# ):
#     """
#     🔍 Semantic employee search endpoint
#     Uses FAISS + text embeddings to find similar employees by skill, project, or description.
#     """
#     # Ensure skill/query text is provided
#     if not skills:
#         return {"error": "Please provide a skill or query text to search."}
    
#     # 🧠 Perform semantic search via FAISS
#     results = query_employee_embeddings(query=skills, top_k=5)

#     # 🧮 Optional post-filter by experience
#     if min_experience > 0:
#         results = [emp for emp in results if emp.experience_years >= min_experience]

#     return results


### UPDATED WITH AVAILABILITY
from fastapi import APIRouter, Query
from backend.models.employee_model import Employee
from backend.services.vector_store import query_employee_embeddings

router = APIRouter(prefix="/employees", tags=["Employees"])

@router.get("/search", response_model=list[Employee])
async def search_employees(
    skills: str = Query(None, description="Search employees by skill or query text"),
    min_experience: int = Query(0, description="Minimum years of experience"),
    availability: str = Query("Available", description="Employee availability (Available/Busy)")
):
    """
    🔍 Semantic employee search endpoint
    Combines FAISS + embeddings + business filters.
    """
    if not skills:
        return {"error": "Please provide a skill or query text to search."}
    
    # Step 1️⃣ - Semantic similarity search via FAISS
    results = query_employee_embeddings(query=skills, top_k=10)  # broaden scope first
    
    # Step 2️⃣ - Apply business rule filters
    filtered_results = []
    for emp in results:
        if emp.availability.lower() == availability.lower() and emp.experience_years >= min_experience:
            filtered_results.append(emp)
    
    # Step 3️⃣ - Return final filtered list
    return filtered_results
