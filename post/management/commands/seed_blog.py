from pathlib import Path

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError

from post.models import Post, Profile


class Command(BaseCommand):
    help = "Create ten demo users with profiles and ten demo posts."

    def handle(self, *args, **options):
        User = get_user_model()

        people = [
            ("maya.chen", "maya.chen@example.com", "Maya Chen", "London, United Kingdom", "technology", "I enjoy writing about thoughtful technology and how it changes everyday life."),
            ("noah.williams", "noah.williams@example.com", "Noah Williams", "New York, United States", "education", "A lifelong learner sharing practical ideas for better study habits."),
            ("aisha.kamara", "aisha.kamara@example.com", "Aisha Kamara", "Dubai, United Arab Emirates", "lifestyle", "I write about mindful routines, wellbeing, and everyday creativity."),
            ("leo.martin", "leo.martin@example.com", "Leo Martin", "Paris, France", "sport", "Football, fitness, and stories from the world of sport."),
            ("sophia.rossi", "sophia.rossi@example.com", "Sophia Rossi", "Rome, Italy", "entertainment", "Exploring films, books, music, and the stories behind them."),
            ("ethan.brown", "ethan.brown@example.com", "Ethan Brown", "Toronto, Canada", "technology", "Building a clearer view of emerging tools and digital culture."),
            ("zara.dubois", "zara.dubois@example.com", "Zara Dubois", "Paris, France", "education", "Sharing useful resources and reflections on modern education."),
            ("kai.tanaka", "kai.tanaka@example.com", "Kai Tanaka", "Tokyo, Japan", "lifestyle", "Finding calm, intention, and beauty in ordinary moments."),
            ("olivia.clarke", "olivia.clarke@example.com", "Olivia Clarke", "Sydney, Australia", "sport", "A sporty perspective on training, community, and active living."),
            ("liam.mueller", "liam.mueller@example.com", "Liam Mueller", "Berlin, Germany", "entertainment", "Reviews, recommendations, and conversations about popular culture."),
        ]

        posts = [
            (
                "Small Technology Habits That Save Time",
                "Digital habits",
                "technology",
                "Most digital time is lost in small interruptions: a notification, a file that cannot be found, or a task scattered across several apps. Start by turning off alerts that do not need an immediate answer. Keep calls and messages from people who may need you, but let promotional updates wait until you choose to check them.\n\n"
                "A simple file-naming rule can save more time than a new tool. Put the project name and a useful date near the beginning, then describe what the file contains. Use the same rule for a whole project so search works predictably. Give current work one obvious home and move completed material out of the way instead of reorganising everything every week.\n\n"
                "Finally, make small routines do the remembering. Put appointments on a calendar, keep a short task list, and schedule backups for a time when your device is usually available. Review the system occasionally: if a tool creates more upkeep than value, remove it. The aim is not to automate every part of life; it is to spend less attention maintaining technology and more attention on the work that matters.",
            ),
            (
                "How to Learn Something Without Burning Out",
                "Study skills",
                "education",
                "Learning becomes exhausting when every session is a long attempt to force information into memory. A more sustainable approach is to decide on one small question before you begin. Read or watch enough to explore it, close the material, and explain what you remember in your own words. The gaps you notice are useful: they show what to revisit instead of making you repeat everything.\n\n"
                "Short sessions work best when they have a clear finish. Try a focused block, take a genuine break, and return later rather than stretching one tired session indefinitely. Revisit important ideas over several days; a little space between attempts helps reveal what has actually stuck. Connect unfamiliar concepts to examples from your own experience, and write down questions while they are still specific.\n\n"
                "Progress is not measured by hours spent at a desk. Sleep, movement, and time away from study help attention recover. If a plan repeatedly feels impossible, reduce its size and keep the habit alive. Ask a teacher or classmate for feedback on one concrete question. Curiosity lasts longer when study includes room to be confused, to rest, and to notice what you can now do that once felt difficult.",
            ),
            (
                "A Calm Morning Routine for Busy People",
                "Morning routines",
                "lifestyle",
                "A calmer morning does not require waking before everyone else or following a perfect checklist. It starts with noticing which decisions make your mornings feel rushed. If finding keys or packing a bag is the daily scramble, prepare those things the night before. If checking messages pulls you into other people’s priorities, give yourself a few quiet minutes before opening them.\n\n"
                "Choose one or two anchors that fit your real schedule: a glass of water, breakfast, a stretch, or looking at the day’s first commitment. Keep each step easy to begin. A routine that takes five minutes and happens most days is more useful than an elaborate plan that works only when nothing goes wrong.\n\n"
                "Busy mornings need a shorter version, not a reason to feel behind. Decide in advance what can be skipped when time is tight, and leave room for unexpected delays. Try the routine for a week and adjust the parts that create friction. The goal is not to control every hour; it is to begin with a little more steadiness and enough flexibility to meet the day as it comes.",
            ),
            (
                "Why Local Sports Teams Matter",
                "Community sport",
                "sport",
                "A local team can be the first place a young person feels they belong to something beyond school or home. Players learn how to communicate, share responsibility, and recover after a difficult match. Those lessons do not depend on winning. They grow from showing up, practising together, and having teammates who notice when someone is missing.\n\n"
                "The community around a team matters just as much as the game. Coaches, volunteers, families, and local facilities make participation possible, often with limited time and money. Fees, equipment, transport, and accessible spaces can quietly exclude people who would benefit most. Clubs that ask families what gets in the way can make practical changes, such as lending equipment or coordinating rides.\n\n"
                "Supporters can help by celebrating effort and improvement alongside results. A welcoming sideline makes it easier for beginners to keep trying and for experienced athletes to handle setbacks. Local sport is not only about producing elite players; it is about creating a regular place to move, build friendships, and contribute. When a team is open to more people, the whole neighbourhood gains a stronger connection.",
            ),
            (
                "The Comfort of Rewatching a Favourite Film",
                "Film rewatching",
                "entertainment",
                "Returning to a familiar film can feel comforting because you know where the story will take you. That predictability leaves room to notice different things: a quiet expression in the background, a line that lands differently now, or the music that signals a change before the characters say it aloud. The film has stayed the same; the viewer has not.\n\n"
                "A rewatch can also turn into a small conversation. Ask a friend which scene they remember most, or compare what each of you notices about the ending. A story that once seemed simple may reveal a different character’s point of view. If the film connects to a particular time in your life, that memory becomes part of the viewing too.\n\n"
                "Comfort viewing does not have to compete with discovering something new. Familiar stories can be a welcome pause, while a curious mood can lead to an unfamiliar director or genre. Pay attention to what draws you back: the atmosphere, the humour, a performance, or simply the chance to know what happens next. That answer can tell you as much about your present self as it does about the film.",
            ),
            (
                "Designing a Simpler Digital Workspace",
                "Digital workspace",
                "technology",
                "A useful digital workspace helps you find the next thing you need without demanding constant attention. Begin with the work you actually do: which files are active, where new tasks arrive, and which tools you open every day? Keep current projects easy to reach and move finished work into an archive with a clear name. A small structure that matches your habits is easier to maintain than a complicated system borrowed from someone else.\n\n"
                "Choose conventions that make sense at a glance. A consistent folder pattern and descriptive file names reduce the need to remember where everything went. If tasks arrive through email, chat, and notes, decide which one place becomes the reliable list; the other sources can point back to it. Pin only frequently used tools so the important ones stay visible.\n\n"
                "Set a brief review when a project ends or once a month. Delete duplicates, update shortcuts, and move stale work out of the active view. Resist reorganising for its own sake: every new folder and label has a small maintenance cost. The best workspace is not the neatest screenshot. It is the one that lets you begin focused work quickly and return to it after an interruption.",
            ),
            (
                "Five Questions to Ask Before Starting a Course",
                "Course selection",
                "education",
                "Before enrolling in a course, describe what you hope to do when it is finished. A clear outcome—building a small project, speaking with more confidence, or qualifying for a particular role—makes it easier to judge whether the syllabus fits. Compare the advertised topics with the actual assignments, and look for examples of the work students produce.\n\n"
                "Check the practical details as carefully as the subject. How many hours does the course expect each week? Are lessons live or self-paced? What happens if you fall behind, and how quickly can you get help? Consider the full cost, including materials, software, travel, and the time you will need to set aside. A low fee is not a bargain if the format does not work for you.\n\n"
                "Finally, ask how you will practise and receive feedback. Watching lessons can introduce ideas, but useful skills grow through trying, making mistakes, and improving. If possible, speak with someone who has taken the course and ask what surprised them. Choose the option that supports your goal and fits your life now—not the one with the most impressive promise.",
            ),
            (
                "Finding Creativity in Your Daily Walk",
                "Walking creativity",
                "lifestyle",
                "A walk can loosen a stuck idea because it changes what your attention has to work with. Instead of staring at the same screen, notice the small details along a familiar route: a shop changing its window, a tree coming into leaf, or the rhythm of footsteps on a different surface. You do not need to turn every observation into art. Letting the mind wander is part of the point.\n\n"
                "If something catches your interest, save one short note or voice memo. A colour, a phrase on a sign, or a question can be enough to return to later. Keep the notes unfinished; collecting impressions is different from demanding an immediate result. On another day, combine two unrelated observations and see whether they suggest a scene, a sketch, or a new way to approach a problem.\n\n"
                "Make the walk easy to repeat. It can be ten minutes around the block, a route through a park, or a few stops on the way home. Leave the phone in your pocket when it is safe to do so, and allow the route to change when curiosity points elsewhere. Creativity often begins with paying attention, and an ordinary walk offers plenty to notice.",
            ),
            (
                "Building Confidence Through Consistent Training",
                "Training habits",
                "sport",
                "Confidence in training grows when effort becomes something you can rely on, not something reserved for days when motivation is high. Pick a goal that describes an action you control: completing two practice sessions, learning a movement, or following a warm-up. Record what you did and how it felt, rather than judging every session by a personal best.\n\n"
                "Progress usually comes from gradual changes. Increase distance, weight, speed, or complexity a little at a time, and give your body a chance to adapt. Rest is part of training, not a reward for exhausting yourself. Sleep, stress, illness, and other responsibilities affect how a session feels; adjusting the plan when circumstances change is a skill, not a failure.\n\n"
                "Feedback can make effort more effective. Ask a coach or experienced partner to watch one specific part of your technique, then practise that adjustment before adding another. Look back after a few weeks and notice what has become easier, what still needs work, and whether the routine fits your life. Confidence built this way is grounded in evidence: you have kept showing up, learned from setbacks, and made progress you can recognise.",
            ),
            (
                "Why Independent Stories Deserve a Wider Audience",
                "Indie storytelling",
                "entertainment",
                "Independent stories often reach audiences without the advertising budgets or familiar names that dominate major releases. They may take creative risks, focus on a local experience, or tell a story from a perspective rarely given the centre of the frame. Finding them can take a little more effort, but that search often leads to work that feels unexpectedly personal.\n\n"
                "Look beyond the most prominent recommendations. Local cinemas, libraries, small festivals, community radio, and independent bookshops can introduce artists whose work is not pushed by a large platform. When something stays with you, share a specific reason: a performance, an image, or an idea that changed how you saw the subject. A thoughtful recommendation helps the next person decide whether to give it a try.\n\n"
                "Supporting a creator does not always mean buying everything they make. Attend a screening, borrow a book, leave a considered review, or join a conversation about the work. Respectful discussion can bring new readers and viewers without pretending every independent project is flawless. A wider audience gives more kinds of storytellers the chance to keep making work—and gives all of us more possibilities to discover.",
            ),
        ]

        image_filenames = {
            "small-technology-habits-that-save-time": "human-digital-habits.jpg",
            "how-to-learn-something-without-burning-out": "human-study-skills.jpg",
            "a-calm-morning-routine-for-busy-people": "human-morning-routines.jpg",
            "why-local-sports-teams-matter": "human-community-sport.jpg",
            "the-comfort-of-rewatching-a-favourite-film": "human-film-rewatching.jpg",
            "designing-a-simpler-digital-workspace": "human-digital-workspace.jpg",
            "five-questions-to-ask-before-starting-a-course": "human-course-selection.jpg",
            "finding-creativity-in-your-daily-walk": "human-walking-creativity.jpg",
            "building-confidence-through-consistent-training": "human-training-habits.jpg",
            "why-independent-stories-deserve-a-wider-audience": "human-indie-storytelling.jpg",
        }

        for username, email, display_name, location, interests, bio in people:
            user, _ = User.objects.update_or_create(
                username=username,
                defaults={"email": email, "is_active": True},
            )
            if not user.has_usable_password():
                user.set_password("BloKOgDemo123!")
                user.save(update_fields=["password"])

            profile, _ = Profile.objects.update_or_create(
                user=user,
                defaults={
                    "display_name": display_name,
                    "location": location,
                    "bio": bio,
                    "interests": interests,
                },
            )
            avatar_filename = f"avatar-{username}.jpg"
            avatar_path = Path(settings.MEDIA_ROOT) / "profile" / avatar_filename
            if not avatar_path.is_file():
                raise CommandError(f"Missing demo profile image: {avatar_path}")
            profile.profile_picture.name = f"profile/{avatar_filename}"
            profile.save(update_fields=["profile_picture"])

        for index, (title, topic, category, content) in enumerate(posts):
            user = User.objects.get(username=people[index][0])
            post, _ = Post.objects.update_or_create(
                title=title,
                defaults={
                    "topic": topic,
                    "content": content,
                    "category": category,
                    "status": "published",
                    "author": user,
                },
            )
            image_filename = image_filenames[post.slug]
            image_path = Path(settings.MEDIA_ROOT) / "posts" / image_filename
            if not image_path.is_file():
                raise CommandError(f"Missing demo post image: {image_path}")
            post.image.name = f"posts/{image_filename}"
            post.save(update_fields=["image"])
            if len(post.content.strip()) < 500 or not post.image:
                raise CommandError(
                    f"Post {post.title!r} must have meaningful content and an image."
                )

        self.stdout.write(
            self.style.SUCCESS("Seeded 10 demo users and verified 10 posts with images.")
        )
