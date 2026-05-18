@router.get("/", response_model=List[schemas.UserResponse])
def list_users(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(dependencies.get_current_superuser)  # только суперпользователь
):
    users = crud.get_users(db, skip, limit)
    return users