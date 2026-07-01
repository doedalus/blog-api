from schemes import UserScheme, TagScheme, CommentScheme, PostScheme

def user_to_scheme(model) -> UserScheme:
    return UserScheme(
        id=model.id,
        username=model.username
    )

def tag_to_scheme(model) -> TagScheme:
    return TagScheme(
        id=model.id,
        name=model.name
    )

def comment_to_scheme(model) -> CommentScheme:
    return CommentScheme(
        id=model.id,
        content=model.content,
        post_id=model.post_id,
        user_id=model.user_id
    )

def post_to_scheme(model) -> PostScheme:
    return PostScheme(
        id=model.id,
        content=model.content,
        title=model.title,
        user_id=model.user_id,
        comments=[comment_to_scheme(comment) for comment in model.comments],
        tags=[tag_to_scheme(tag) for tag in model.tags]
    )