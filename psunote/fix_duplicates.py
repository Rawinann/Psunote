from noteapp import app
from noteapp import models
from sqlalchemy.sql import func


def remove_duplicate_tags():
    """
    Removes duplicate tags by keeping the oldest one and re-assigning notes.
    """
    db = models.db

    with app.app_context():
        # Find duplicate tags
        duplicate_tag_names = (
            db.session.query(models.Tag.name)
            .group_by(models.Tag.name)
            .having(func.count(models.Tag.name) > 1)
            .all()
        )

        if not duplicate_tag_names:
            print("ไม่พบแท็กที่ซ้ำกัน")
            return

        print("พบแท็กที่ซ้ำกัน:", [name[0] for name in duplicate_tag_names])

        for tag_name, in duplicate_tag_names:
            print(f"กำลังแก้ไขแท็ก: {tag_name}")

            # Get all tags with the same name, ordered by creation date
            all_tags_with_name = (
                db.session.query(models.Tag)
                .filter(models.Tag.name == tag_name)
                .order_by(models.Tag.id)
                .all()
            )

            # Keep the first (oldest) tag
            primary_tag = all_tags_with_name[0]

            # Get the other (duplicate) tags
            duplicate_tags = all_tags_with_name[1:]

            for dup_tag in duplicate_tags:
                # Re-assign notes from the duplicate tag to the primary tag
                for note in list(dup_tag.notes):
                    note.tags.remove(dup_tag)
                    note.tags.append(primary_tag)

                # Delete the duplicate tag
                db.session.delete(dup_tag)

        db.session.commit()
        print("แก้ไขแท็กที่ซ้ำกันเรียบร้อยแล้ว")

if __name__ == "__main__":
    remove_duplicate_tags()