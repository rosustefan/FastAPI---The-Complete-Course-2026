FastAPI apps contained in this project:
* books.py
* books2.py
* TodoApp/main.py

Need these apps for the TodoApp:
* sqlite3
* homebrew (for macOS)

To run a FastAPI app, use this command:
* `uvicorn.exe <app_name>:app --reload`

To run the TodoApp, use these commands:
* `cd TodoApp`
* `uvicorn TodoApp.main:app --reload`


FastAPI is now compatible with both Pydantic v1 and Pydantic v2.
Based on how new the version of FastAPI you are using, there could be small method name changes.

The three biggest are:
* .dict() function is now renamed to .model_dump()
* schema_extra function within a Config class is now renamed to json_schema_extra
* Optional variables need a =None example: id: Optional[int] = None

When new routes are not detected, check for a hanging `python` process:
* `Get-Process python | Select-Object Id, ProcessName, StartTime`
... and kill it using:
* `Stop-Process -Name "python" -Force`
