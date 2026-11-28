from pathlib import Path

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError

from post.models import Post, Profile


def build_article(title, category, introduction, focus_points):
    paragraphs = [
        title,
        "",
        "Introduction",
        introduction,
        (
            f"This is a practical look at {title.lower()}. Rather than treating the subject "
            "as a quick fix or a perfect routine, the aim is to understand the small choices "
            "that shape the experience over time. Real life is rarely tidy: schedules change, "
            "people have different needs, and good intentions can meet genuine constraints. "
            "A useful approach makes room for those realities and still leaves space to make "
            "progress."
        ),
        "",
        "Begin with the situation you actually have",
        (
            f"Before making a plan, notice where {category} already appears in your day. "
            "Think about what happens before a decision, what makes the next step easier, "
            "and what tends to interrupt it. Specific observations are more useful than "
            "judgments such as being disciplined or unmotivated. They show which parts of "
            "the situation can be changed and which ones need to be accommodated. A short "
            "note written at the end of the day can reveal patterns that are hard to see "
            "while everything is happening."
        ),
        "",
    ]

    section_openers = [
        "Start by describing it in a real, ordinary situation rather than an ideal version of the day.",
        "It helps to separate what you can influence from what depends on timing, resources, or other people.",
        "A small example is often more informative than a broad goal because it makes the next action visible.",
        "Give this idea enough attention to notice both what is working and where friction begins.",
    ]
    section_followups = [
        "Choose one modest experiment, decide when you will try it, and make the result easy to notice. The point is not to prove that a method works for everyone; it is to learn whether it fits your circumstances. If the first attempt feels awkward, write down what made it difficult before changing the whole plan.",
        "Keep the surrounding circumstances in view. Time, energy, access, confidence, and support all affect what is realistic. A plan that ignores those details can look impressive on paper and fail in practice. Adjusting the size or timing of a step is not giving up; it is how a useful routine becomes sustainable.",
        "After trying it, take a moment to review the result without turning one day into a verdict. Ask what felt clear, what took more effort than expected, and what you would change next time. This kind of reflection turns ordinary experience into useful information and helps the next decision feel less like guesswork.",
        "When possible, explain the approach to another person or write it down in your own words. Doing so can expose assumptions and make the idea easier to repeat. Keep the notes brief and specific: what you tried, what happened, and what you want to test next. Over time, a few honest observations are more valuable than a perfect-looking plan.",
    ]

    for index, focus in enumerate(focus_points, start=1):
        opener = section_openers[(index - 1) % len(section_openers)]
        followup = section_followups[(index - 1) % len(section_followups)]
        paragraphs.extend(
            [
                f"{index}. {focus}",
                (
                    f"{opener} When you consider {focus.lower()}, look for the specific "
                    "moment when it matters: what you were trying to do, what information "
                    "you had, and what options were available. That context keeps the idea "
                    "grounded. It also makes room for different experiences, since a choice "
                    "that helps one person may need to be adapted by someone with a different "
                    "schedule, background, or set of responsibilities."
                ),
                (
                    f"Put {focus.lower()} into practice by choosing one action small enough "
                    "to repeat. Make the action concrete, give it a natural place in your "
                    "routine, and decide what would count as a useful result. If it depends "
                    "on another person, a device, or a particular setting, include that in "
                    "the plan instead of hoping it will sort itself out. Clear expectations "
                    "reduce unnecessary pressure and make it easier to learn from the attempt."
                ),
                followup,
                "",
            ]
        )

    paragraphs.extend(
        [
            "Turn the ideas into a workable plan",
            (
                "A plan is strongest when it is simple enough to remember and flexible "
                "enough to survive an ordinary difficult day. Pick one or two of the ideas "
                "above rather than trying to change everything at once. Decide what the "
                "first step looks like, when you will review it, and what support would "
                "make it easier. If a step repeatedly does not happen, treat that as "
                "information about the plan, not proof that you lack commitment."
            ),
            (
                "It can help to write down a short before-and-after note. Before you begin, "
                "record what you expect and what might get in the way. Afterwards, note "
                "what actually happened. This comparison helps separate a useful adjustment "
                "from an assumption. Keep the process lightweight: a few honest sentences "
                "are enough to spot a pattern without turning an everyday activity into "
                "another demanding project."
            ),
            (
                "Review progress over a period that makes sense for the subject. Some "
                "changes are immediately noticeable; others only become clear after several "
                "attempts. Look for signs such as less friction, better understanding, "
                "greater confidence, or a stronger sense of connection. Not every result "
                "needs to be measured with a number. The important thing is to decide in "
                "advance what you will pay attention to and to be honest about what you find."
            ),
            "",
            "Questions worth carrying forward",
            (
                f"What would a helpful version of {title.lower()} look like in your own "
                "circumstances? Which part feels easiest to try, and which part would need "
                "more support? What might you learn by making one small change and observing "
                "the result? These questions are invitations to pay attention, not a test "
                "with a single correct answer. Your own experience is an important part of "
                "the evidence."
            ),
            (
                "It is also worth asking whose perspective is missing from the conversation. "
                "Listening to people with different experiences can reveal practical "
                "barriers or possibilities that are easy to overlook. Keep that listening "
                "curious and respectful. The goal is not to collect opinions that agree "
                "with a preferred conclusion, but to understand the subject more clearly "
                "and make choices with better context."
            ),
            "",
            "A closing thought",
            (
                f"The ideas in this article are starting points for thinking about {title.lower()}, "
                "not rules that everyone must follow. Choose what is useful, adapt it to "
                "your life, and let go of anything that does not serve the goal. Meaningful "
                "progress often looks ordinary while it is happening: a thoughtful question, "
                "a small experiment, a conversation, or a decision to try again with a better "
                "understanding of what you need."
            ),
            (
                "Above all, stay open to learning. Notice the people and circumstances "
                "around you, be willing to revise a first idea, and give consistent effort "
                "time to add up. The most useful outcome is not a flawless routine or a "
                "perfect answer. It is a clearer sense of what matters, a next step that "
                "feels possible, and enough curiosity to keep exploring."
            ),
        ]
    )
    return "\n\n".join(paragraphs)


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
            ("Small Technology Habits That Save Time", "Digital habits", "technology", "Small habits can make a big difference in how we use technology. Here are practical ways to organise your digital life, remove distractions, and spend less time managing your tools.", [
                "decide which notifications genuinely need your attention",
                "create a simple and consistent system for naming files",
                "group routine online tasks into a predictable time",
                "use calendar reminders for commitments rather than every thought",
                "review privacy and account settings before a problem appears",
                "keep a short list of trusted tools instead of collecting apps",
                "make backups part of a routine you already follow",
                "set boundaries between focused work and casual browsing",
            ]),
            ("How to Learn Something Without Burning Out", "Study skills", "education", "Learning works best when curiosity leads the way. This post explores short study sessions, realistic goals, and simple ways to keep your attention fresh.", [
                "turn a large learning goal into a question you can answer",
                "choose a study session length that leaves room for focus",
                "recall ideas from memory before rereading your notes",
                "connect new information to examples you already understand",
                "space practice across several days instead of cramming",
                "notice confusion early and turn it into a specific question",
                "ask for feedback that describes a next step",
                "protect rest so that learning has time to settle",
            ]),
            ("A Calm Morning Routine for Busy People", "Morning routines", "lifestyle", "A good morning does not need a complicated checklist. Start with a few intentional choices that help you feel prepared and grounded.", [
                "prepare one small thing the evening before",
                "leave a little space between waking up and checking messages",
                "choose a realistic first task instead of planning a perfect day",
                "make water and breakfast easy to reach",
                "use light movement to wake your body gently",
                "allow the routine to change on unusually busy mornings",
                "identify which morning decisions create the most stress",
                "measure success by how the morning feels, not by a long checklist",
            ]),
            ("Why Local Sports Teams Matter", "Community sport", "sport", "Local teams bring neighbours together and give young athletes a place to belong. We look at the community, confidence, and joy behind local sport.", [
                "create a welcoming place for young people to participate",
                "build friendships across neighbourhoods and generations",
                "teach cooperation through shared goals and responsibility",
                "make access and affordability part of the conversation",
                "recognise volunteers who keep teams running",
                "celebrate effort as well as a match result",
                "help athletes return from setbacks with support",
                "connect teams with schools, families, and local spaces",
            ]),
            ("The Comfort of Rewatching a Favourite Film", "Film rewatching", "entertainment", "Returning to a favourite film can feel like catching up with an old friend. Familiar stories offer fresh details, memories, and a sense of comfort.", [
                "notice how a familiar story changes with your own perspective",
                "pay attention to background details you missed the first time",
                "recognise the role that music plays in emotional memory",
                "share a favourite scene and hear what someone else sees",
                "consider how pacing makes a story feel reassuring",
                "make room for comfort viewing without dismissing new work",
                "connect a film to a memory or period in your life",
                "explore what makes a story worth returning to",
            ]),
            ("Designing a Simpler Digital Workspace", "Digital workspace", "technology", "A focused digital workspace should make work easier, not more complicated. Learn how to reduce clutter, create clear folders, and choose useful shortcuts.", [
                "keep active work visible and archive completed projects",
                "choose folder names that make sense months later",
                "reduce the number of places where new tasks can appear",
                "pin only the tools that support regular work",
                "make file search easier with consistent naming",
                "separate reference material from current responsibilities",
                "review the workspace when a project reaches a natural pause",
                "make the setup comfortable for the way you actually work",
            ]),
            ("Five Questions to Ask Before Starting a Course", "Course selection", "education", "Choosing a course is easier when you know what you want to gain. These five questions can help you compare options and commit to a realistic plan.", [
                "identify what you hope to be able to do afterwards",
                "check whether the course assumes knowledge you do not have",
                "compare the time commitment with your current responsibilities",
                "find out how practice and feedback are provided",
                "consider whether the teaching format suits your learning",
                "look for clear examples of the skills you will develop",
                "ask what support is available when you get stuck",
                "decide how you will use the learning beyond the course",
            ]),
            ("Finding Creativity in Your Daily Walk", "Walking creativity", "lifestyle", "A daily walk is a simple way to reset your mind and notice details you might otherwise miss. It can also become a reliable source of creative ideas.", [
                "notice small changes in a familiar route",
                "collect sensory details without trying to turn each into an idea",
                "let your attention move away from a screen for a while",
                "keep a simple note for an image or phrase worth remembering",
                "try a different route when curiosity calls for it",
                "make the walk short enough to fit an ordinary day",
                "use a pause in movement to think through a creative problem",
                "return to your notes later and see what still feels interesting",
            ]),
            ("Building Confidence Through Consistent Training", "Training habits", "sport", "Confidence often grows from repeatable effort rather than dramatic breakthroughs. Consistency helps you measure progress and enjoy the process.", [
                "set a training goal that is specific and achievable",
                "build a warm-up that helps you arrive mentally as well as physically",
                "increase challenge gradually instead of rushing progress",
                "record effort and recovery alongside performance",
                "adjust training when sleep, stress, or health changes",
                "learn a technique through focused practice and feedback",
                "recognise consistency even when progress is not immediately visible",
                "make rest part of the plan rather than an afterthought",
            ]),
            ("Why Independent Stories Deserve a Wider Audience", "Indie storytelling", "entertainment", "Independent creators bring unusual voices and perspectives to art. Discovering their work can lead to surprising stories and memorable conversations.", [
                "seek out voices beyond the most visible recommendations",
                "notice how creative limits can lead to inventive choices",
                "support creators through thoughtful sharing and discussion",
                "consider the perspective a story brings into view",
                "look for local screenings, readings, and community events",
                "recommend work with context about why it mattered to you",
                "make room for unfamiliar styles before deciding they are not for you",
                "value conversation and discovery as part of the experience",
            ]),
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

        for index, (title, topic, category, introduction, focus_points) in enumerate(posts):
            user = User.objects.get(username=people[index][0])
            post, _ = Post.objects.update_or_create(
                title=title,
                defaults={
                    "topic": topic,
                    "content": build_article(
                        title, category, introduction, focus_points
                    ),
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
            if len(post.content) < 5000 or not post.image:
                raise CommandError(
                    f"Post {post.title!r} must have at least 5,000 characters and an image."
                )

        self.stdout.write(
            self.style.SUCCESS("Seeded 10 demo users and verified 10 long-form posts with images.")
        )
